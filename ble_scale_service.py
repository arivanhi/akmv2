#!/usr/bin/env python3
"""
ble_scale_service.py - Layanan BLE Terpadu MEDISYN (AKMv2)
1. Tensimeter BLE Omron HEM-7156T (Service 0x1810, Characteristic 0x2A35 Blood Pressure Measurement)
2. Timbangan Berat Badan BLE eufy T9120 / Smart Scale A1 (MAC default BC:0F:B7:1B:6E:B0, Service 0xFFF0 / Notify 0xFFF4 & Adv 0xCF)
3. Alat Ukur Tinggi Badan Ultrasonik BLE bleScaleHeight (ESP32-C3 + HC-SR04, MAC default DC:B4:D9:8C:4C:1E, Service 4fafc201... / Char beb5483e...)
Menggunakan single-radio adapter lock (hci0) agar semua pemindaian dan koneksi GATT berjalan aman tanpa bentrok.
"""

import os
import time
import json
import struct
import asyncio
import subprocess
from datetime import datetime
import paho.mqtt.client as mqtt

try:
    from bleak import BleakClient, BleakScanner
    HAS_BLEAK = True
except ImportError:
    HAS_BLEAK = False

BASE_DIR               = os.path.dirname(os.path.abspath(__file__))
CALIBRATION_FILE       = os.path.join(BASE_DIR, "calibration_config.json")

MQTT_BROKER            = os.getenv("MQTT_BROKER_HOST", "localhost")
MQTT_PORT              = int(os.getenv("MQTT_BROKER_PORT", "1883"))
MQTT_CMD_TOPIC         = "akm/command"
MQTT_OMRON_CMD_TOPIC   = "medical/cmd/omron"
MQTT_ANTHRO_CMD_TOPIC  = "medical/cmd/anthro_ble"
MQTT_STOP_TOPIC        = "medical/cmd/stop_all"
MQTT_OMRON_DATA_TOPIC  = "medical/omron"
MQTT_ANTHRO_DATA_TOPIC = "medical/anthro_ble"
MQTT_PREDICTION_TOPIC  = "akm/prediction_data"
MQTT_STATUS_TOPIC      = "akm/connect"

# 1. Tensimeter Omron HEM-7156T Standard BLE Blood Pressure UUIDs
DEFAULT_OMRON_MAC      = os.getenv("BLE_OMRON_MAC", "00:5F:BF:E2:25:DC").upper()
DEFAULT_OMRON_NAME     = "BLEsmart_0000057A005FBFE225DC"
UUID_BP_SERVICE        = "00001810-0000-1000-8000-00805f9b34fb"
UUID_BP_MEASUREMENT    = "00002a35-0000-1000-8000-00805f9b34fb"
UUID_CURRENT_TIME      = "00002a2b-0000-1000-8000-00805f9b34fb"
UUID_BATTERY_LEVEL     = "00002a19-0000-1000-8000-00805f9b34fb"
UUID_RACP              = "00002a52-0000-1000-8000-00805f9b34fb"
OMRON_COMPANY_ID       = 0x020E

# 2. Timbangan Berat Badan BLE eufy T9120 (Smart Scale A1)
DEFAULT_WEIGHT_MAC     = os.getenv("BLE_WEIGHT_MAC", "BC:0F:B7:1B:6E:B0").upper()
DEFAULT_WEIGHT_NAME    = os.getenv("BLE_WEIGHT_NAME", "eufy T9120")
EUFY_SERVICE_UUID      = "0000fff0-0000-1000-8000-00805f9b34fb"
EUFY_NOTIFY_UUID       = "0000fff4-0000-1000-8000-00805f9b34fb"
EUFY_ALT_NOTIFY_UUID   = "0000fff2-0000-1000-8000-00805f9b34fb"
EUFY_WRITE_UUID        = "0000fff1-0000-1000-8000-00805f9b34fb"
STD_WEIGHT_UUID        = "00002a9d-0000-1000-8000-00805f9b34fb"
STD_BODY_COMP_UUID     = "00002a9c-0000-1000-8000-00805f9b34fb"

# 3. Alat Ukur Tinggi Badan BLE ESP32-C3 + HC-SR04 (esp32c3_height_ble.ino)
DEFAULT_HEIGHT_MAC     = os.getenv("BLE_HEIGHT_MAC", "DC:B4:D9:8C:4C:1E").upper()
DEFAULT_HEIGHT_NAME    = os.getenv("BLE_HEIGHT_NAME", "bleScaleHeight")
HEIGHT_SERVICE_UUID    = "4fafc201-1fb5-459e-8fcc-c5c9c331914b"
HEIGHT_CHAR_UUID       = "beb5483e-36e1-4688-b7f5-ea07361b26a8"

mqtt_client            = None
main_loop              = None
ble_adapter_lock       = None

omron_busy             = False
omron_cancel_requested = False
anthro_busy            = False
anthro_cancel_requested = False


def _read_calib_json() -> dict:
    if os.path.exists(CALIBRATION_FILE):
        try:
            with open(CALIBRATION_FILE, "r") as f:
                data = json.load(f)
                if isinstance(data, dict):
                    return data
        except Exception:
            pass
    return {}


def _write_calib_section(section_key: str, updates: dict):
    try:
        data = _read_calib_json()
        sec = data.get(section_key) if isinstance(data.get(section_key), dict) else {}
        sec.update(updates)
        data[section_key] = sec
        with open(CALIBRATION_FILE, "w") as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        print(f"[BLE CFG WARN] Gagal menyimpan {section_key}: {e}")


def load_omron_config():
    cfg = {"mac": DEFAULT_OMRON_MAC, "name": DEFAULT_OMRON_NAME, "model": "HEM-7156T"}
    om = _read_calib_json().get("omron")
    if isinstance(om, dict):
        if om.get("mac"):
            cfg["mac"] = str(om["mac"]).strip().upper()
        if om.get("name"):
            cfg["name"] = str(om["name"]).strip()
        if om.get("model"):
            cfg["model"] = str(om["model"]).strip()
    return cfg


def save_omron_config(mac, name=None):
    upd = {
        "mac": str(mac).strip().upper(),
        "model": "HEM-7156T",
        "paired_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    if name:
        upd["name"] = str(name).strip()
    _write_calib_section("omron", upd)


def load_weight_config():
    cfg = {
        "mac": DEFAULT_WEIGHT_MAC,
        "name": DEFAULT_WEIGHT_NAME,
        "model": "Eufy Smart Scale A1 (T9120)"
    }
    ws = _read_calib_json().get("weight_scale")
    if isinstance(ws, dict):
        if ws.get("mac"):
            cfg["mac"] = str(ws["mac"]).strip().upper()
        if ws.get("name"):
            cfg["name"] = str(ws["name"]).strip()
        if ws.get("model"):
            cfg["model"] = str(ws["model"]).strip()
    return cfg


def save_weight_config(mac, name=None, extra=None):
    upd = {
        "mac": str(mac).strip().upper(),
        "model": "Eufy Smart Scale A1 (T9120)",
        "paired_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    if name:
        upd["name"] = str(name).strip()
    if isinstance(extra, dict):
        upd.update(extra)
    _write_calib_section("weight_scale", upd)


def load_height_config():
    cfg = {
        "mac": DEFAULT_HEIGHT_MAC,
        "name": DEFAULT_HEIGHT_NAME,
        "model": "ESP32-C3 Ultrasonik (HC-SR04)"
    }
    hs = _read_calib_json().get("height_sensor")
    if isinstance(hs, dict):
        if hs.get("mac"):
            cfg["mac"] = str(hs["mac"]).strip().upper()
        if hs.get("name"):
            cfg["name"] = str(hs["name"]).strip()
        if hs.get("model"):
            cfg["model"] = str(hs["model"]).strip()
    return cfg


def save_height_config(mac, name=None, extra=None):
    upd = {
        "mac": str(mac).strip().upper(),
        "model": "ESP32-C3 Ultrasonik (HC-SR04)",
        "paired_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    if name:
        upd["name"] = str(name).strip()
    if isinstance(extra, dict):
        upd.update(extra)
    _write_calib_section("height_sensor", upd)


def decode_ieee11073_sfloat(data_2bytes: bytes) -> float:
    """Menguraikan format IEEE-11073 16-bit SFLOAT (little-endian) dari karakteristik 0x2A35."""
    raw = struct.unpack("<H", data_2bytes)[0]
    mantissa = raw & 0x0FFF
    exponent = (raw >> 12) & 0x0F
    if exponent >= 0x08:
        exponent = -((0x0F + 1) - exponent)
    if mantissa >= 0x0800:
        mantissa = -((0x0FFF + 1) - mantissa)
    return float(mantissa * (10 ** exponent))


def is_omron_ble_device(device, adv_data, target_mac=None) -> bool:
    """Mendeteksi apakah paket iklan BLE berasal dari Tensimeter Omron HEM-7156T / BLEsmart."""
    addr = (device.address or "").upper()
    name = (device.name or (adv_data.local_name if adv_data else "") or "").upper()

    if target_mac and addr == target_mac.upper():
        return True
    if "BLESMART" in name or "OMRON" in name or "HEM-" in name or "HEM7156" in name:
        return True
    if addr.startswith("00:5F:BF") or addr.startswith("28:FF:B2"):
        return True
    if adv_data:
        uuids = [u.lower() for u in (adv_data.service_uuids or [])]
        if UUID_BP_SERVICE in uuids:
            return True
        if OMRON_COMPANY_ID in (adv_data.manufacturer_data or {}):
            return True
    return False


def is_weight_ble_device(device, adv_data, target_mac=None) -> bool:
    """Mendeteksi apakah paket iklan BLE berasal dari Timbangan Berat Badan eufy T9120."""
    addr = (device.address or "").upper()
    name = (device.name or (adv_data.local_name if adv_data else "") or "").upper()

    if target_mac and addr == target_mac.upper():
        return True
    if "EUFY" in name or "T9120" in name:
        return True
    if adv_data:
        uuids = [u.lower() for u in (adv_data.service_uuids or [])]
        if EUFY_SERVICE_UUID in uuids and (addr.startswith("BC:0F:B7") or 0x0FBC in (adv_data.manufacturer_data or {})):
            return True
    return False


def is_height_ble_device(device, adv_data, target_mac=None, target_name=None) -> bool:
    """Mendeteksi apakah paket iklan BLE berasal dari Alat Ukur Tinggi Badan ESP32-C3 (bleScaleHeight)."""
    addr = (device.address or "").upper()
    name = (device.name or (adv_data.local_name if adv_data else "") or "").upper()
    tname = (target_name or DEFAULT_HEIGHT_NAME).upper()

    if target_mac and addr == target_mac.upper():
        return True
    if "BLESCALEHEIGHT" in name or (tname and tname in name):
        return True
    if adv_data:
        uuids = [u.lower() for u in (adv_data.service_uuids or [])]
        if HEIGHT_SERVICE_UUID in uuids:
            return True
    return False


def parse_eufy_t9120_frame(frame: bytes):
    """
    Menguraikan paket 11-byte protokol Eufy Smart Scale A1 (T9120) berawalan 0xCF:
      frame[0]    = 0xCF (header)
      frame[3..4] = uint16 little-endian berat badan * 100 (kg)
      frame[9]    = status: 0x01 (masih mengukur), 0x00 (berat terkunci / final), 0x02 (overload)
      frame[10]   = XOR checksum dari frame[0..9]
    """
    if not frame or len(frame) < 11 or frame[0] != 0xCF:
        return None
    pkt = bytes(frame[:11])
    xor_calc = 0
    for b in pkt[:10]:
        xor_calc ^= b
    checksum_ok = (xor_calc == pkt[10])

    weight_kg = round(((pkt[4] << 8) | pkt[3]) / 100.0, 2)
    status_byte = pkt[9]
    is_final = (status_byte == 0x00)
    overloaded = (status_byte == 0x02)

    return {
        "weight_kg": weight_kg,
        "is_final": is_final,
        "overloaded": overloaded,
        "status_byte": status_byte,
        "checksum_ok": checksum_ok,
        "raw_hex": pkt.hex()
    }


def extract_eufy_adv_weight(adv_data):
    """Mengekstrak frame 0xCF dari Manufacturer Data iklan BLE eufy T9120 bila tersedia."""
    if not adv_data or not adv_data.manufacturer_data:
        return None
    for _comp_id, mbytes in adv_data.manufacturer_data.items():
        b = bytes(mbytes)
        if len(b) >= 15 and b[4] == 0xCF:
            parsed = parse_eufy_t9120_frame(b[4:15])
            if parsed and parsed["checksum_ok"]:
                return parsed
        elif len(b) >= 11 and b[0] == 0xCF:
            parsed = parse_eufy_t9120_frame(b[0:11])
            if parsed and parsed["checksum_ok"]:
                return parsed
    return None


def parse_generic_ble_weight(data: bytes):
    """Fallback parser untuk karakteristik standar BLE Weight Scale (0x2A9D / 0x2A9C)."""
    if not data:
        return None
    if len(data) >= 11 and data[0] == 0xCF:
        p = parse_eufy_t9120_frame(data)
        if p:
            return {"val": p["weight_kg"], "stable": p["is_final"], "raw_hex": p["raw_hex"]}
    if len(data) >= 13:
        ctrl_byte = data[0]
        stable = (ctrl_byte & 0x02) != 0
        catty = (ctrl_byte & 0x01) != 0
        lbs = (ctrl_byte & 0x10) != 0
        raw = int.from_bytes(data[11:13], byteorder="little")
        if catty:
            kg = (raw / 100.0) * 0.5
        elif lbs:
            kg = (raw / 100.0) * 0.453592
        else:
            kg = raw / 200.0
        return {"val": round(kg, 2), "stable": stable, "raw_hex": bytes(data).hex()}
    if len(data) >= 3:
        flags = data[0]
        is_imperial = bool(flags & 0x01)
        raw = struct.unpack("<H", data[1:3])[0]
        kg = (raw * 0.01 * 0.453592) if is_imperial else (raw * 0.005)
        return {"val": round(kg, 2), "stable": True, "raw_hex": bytes(data).hex()}
    return None


class OmronMeasurementCollector:
    def __init__(self):
        self.records = []
        self.raw_packets = []
        self.last_packet_ts = 0.0
        self._seq = 0

    def notification_handler(self, sender, data: bytearray):
        self.last_packet_ts = time.time()
        raw_hex = bytes(data).hex()
        self.raw_packets.append(raw_hex)
        print(f"[OMRON 0x2A35] Paket masuk ({len(data)} bytes): {raw_hex}")

        if len(data) < 7:
            return

        try:
            flags = data[0]
            unit_is_kpa = bool(flags & 0x01)
            has_timestamp = bool(flags & 0x02)
            has_pulse = bool(flags & 0x04)
            has_user_id = bool(flags & 0x08)
            has_status = bool(flags & 0x10)

            idx = 1
            sys_val = decode_ieee11073_sfloat(data[idx:idx + 2])
            dia_val = decode_ieee11073_sfloat(data[idx + 2:idx + 4])
            map_val = decode_ieee11073_sfloat(data[idx + 4:idx + 6])
            idx += 6

            if unit_is_kpa:
                sys_val *= 7.50062
                dia_val *= 7.50062
                map_val *= 7.50062

            dt_obj = datetime(2000, 1, 1, 0, 0, 0)
            ts_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            if has_timestamp and len(data) >= idx + 7:
                year = struct.unpack("<H", data[idx:idx + 2])[0]
                month = data[idx + 2]
                day = data[idx + 3]
                hour = data[idx + 4]
                minute = data[idx + 5]
                second = min(data[idx + 6], 59)
                idx += 7
                try:
                    if 2015 <= year <= 2100 and 1 <= month <= 12 and 1 <= day <= 31:
                        dt_obj = datetime(year, month, day, hour, minute, second)
                        ts_str = dt_obj.strftime("%Y-%m-%d %H:%M:%S")
                except Exception:
                    pass

            pulse_val = 0.0
            if has_pulse and len(data) >= idx + 2:
                pulse_val = decode_ieee11073_sfloat(data[idx:idx + 2])
                idx += 2

            user_id = 1
            if has_user_id and len(data) >= idx + 1:
                user_id = int(data[idx])
                idx += 1

            status_flags = 0
            if has_status and len(data) >= idx + 2:
                status_flags = struct.unpack("<H", data[idx:idx + 2])[0]

            sys_int = int(round(sys_val))
            dia_int = int(round(dia_val))
            map_int = int(round(map_val))
            pulse_int = int(round(pulse_val))

            if 30 <= sys_int <= 300 and 20 <= dia_int <= 220:
                self._seq += 1
                rec = {
                    "seq": self._seq,
                    "datetime": dt_obj,
                    "measured_at": ts_str,
                    "sys": sys_int,
                    "dia": dia_int,
                    "map": map_int,
                    "pulse": pulse_int,
                    "unit": "mmHg",
                    "user_id": user_id,
                    "status_flags": status_flags,
                    "raw_hex": raw_hex
                }
                self.records.append(rec)
                print(f"[OMRON DECODED] #{self._seq}: {sys_int}/{dia_int} mmHg, Pulse={pulse_int} bpm ({ts_str})")
        except Exception as e:
            print(f"[OMRON PARSE ERR] {e}")


def publish_omron_event(payload: dict):
    if mqtt_client:
        mqtt_client.publish(MQTT_OMRON_DATA_TOPIC, json.dumps(payload))


def publish_anthro_event(payload: dict):
    if mqtt_client:
        mqtt_client.publish(MQTT_ANTHRO_DATA_TOPIC, json.dumps(payload))


def publish_scanning_progress(target_mode: str, message: str, remaining: int = 0, progress: int = 50):
    if mqtt_client:
        mqtt_client.publish(MQTT_PREDICTION_TOPIC, json.dumps({
            "type": target_mode,
            "target_mode": target_mode,
            "status": "scanning",
            "remaining": remaining,
            "progress": progress,
            "message": message
        }))


def publish_measurement(tipe, nilai, extra=None):
    if mqtt_client:
        payload = {
            "type": tipe,
            "status": "done",
            "value": round(float(nilai), 2)
        }
        if isinstance(extra, dict):
            payload.update(extra)
        mqtt_client.publish(MQTT_PREDICTION_TOPIC, json.dumps(payload))
        print(f"[BLE SUCCESS] {tipe}: {round(float(nilai), 2)}")


def publish_ble_error(tipe, message):
    if mqtt_client:
        mqtt_client.publish(MQTT_PREDICTION_TOPIC, json.dumps({
            "type": tipe,
            "status": "error",
            "message": message
        }))


async def sync_omron_current_time(client: BleakClient):
    """Menyinkronkan jam Raspberry Pi ke Current Time Service (0x1805 / 0x2A2B) Omron jika tersedia."""
    try:
        char = client.services.get_characteristic(UUID_CURRENT_TIME)
        if char and "write" in char.properties:
            now = datetime.now()
            ct_bytes = struct.pack(
                "<HBBBBBBBB",
                now.year, now.month, now.day,
                now.hour, now.minute, now.second,
                now.isoweekday(), 0, 1
            )
            await client.write_gatt_char(UUID_CURRENT_TIME, ct_bytes, response=True)
            print(f"[OMRON TIME] Jam tensimeter disinkronkan ke {now.strftime('%Y-%m-%d %H:%M:%S')}")
    except Exception:
        pass


async def handle_omron_pair_task(requested_mac=None):
    global omron_busy, omron_cancel_requested
    if not HAS_BLEAK:
        publish_omron_event({
            "status": "pair_error",
            "message": "Library Bleak BLE tidak tersedia pada container."
        })
        return

    cfg = load_omron_config()
    target_mac = (requested_mac or cfg.get("mac") or DEFAULT_OMRON_MAC).strip().upper()

    async with ble_adapter_lock:
        omron_busy = True
        omron_cancel_requested = False
        try:
            publish_omron_event({
                "status": "pairing_progress",
                "message": "Memindai Tensimeter Omron HEM-7156T... Tahan tombol Bluetooth di tensimeter hingga muncul '-P-' berkedip."
            })

            found_holder = [None, None]
            found_event = asyncio.Event()

            def _on_detect(device, adv_data):
                if not found_holder[0] and is_omron_ble_device(device, adv_data, target_mac=target_mac if requested_mac else None):
                    found_holder[0] = device
                    found_holder[1] = adv_data
                    found_event.set()

            scanner = BleakScanner(detection_callback=_on_detect)
            await scanner.start()
            try:
                for sec in range(35, 0, -1):
                    if omron_cancel_requested:
                        await scanner.stop()
                        publish_omron_event({"status": "pair_error", "message": "Pairing dibatalkan."})
                        return
                    if found_event.is_set():
                        break
                    if sec % 5 == 0:
                        publish_omron_event({
                            "status": "pairing_progress",
                            "message": f"Menunggu sinyal '-P-' dari Omron HEM-7156T..."
                        })
                    await asyncio.sleep(1.0)
            finally:
                try:
                    await scanner.stop()
                except Exception:
                    pass

            if not found_holder[0]:
                publish_omron_event({
                    "status": "pair_error",
                    "message": "Tensimeter Omron tidak terdeteksi. Pastikan tombol Bluetooth di tensimeter ditekan tahan hingga muncul '-P-' berkedip."
                })
                return

            dev = found_holder[0]
            adv = found_holder[1]
            dev_mac = dev.address.upper()
            dev_name = dev.name or (adv.local_name if adv else None) or cfg.get("name") or DEFAULT_OMRON_NAME

            publish_omron_event({
                "status": "pairing_progress",
                "message": f"Ditemukan {dev_name} ({dev_mac}). Menghubungkan & melakukan Bonding BLE..."
            })

            collector = OmronMeasurementCollector()
            async with BleakClient(dev, timeout=18.0) as client:
                try:
                    await client.pair()
                except Exception as e:
                    print(f"[OMRON PAIR INFO] pair(): {e}")

                subprocess.run(["bluetoothctl", "trust", dev_mac], capture_output=True, timeout=5)
                await sync_omron_current_time(client)
                try:
                    await client.start_notify(UUID_BP_MEASUREMENT, collector.notification_handler)
                    await asyncio.sleep(3.5)
                    try:
                        await client.stop_notify(UUID_BP_MEASUREMENT)
                    except Exception:
                        pass
                except Exception as e:
                    print(f"[OMRON PAIR NOTIFY INFO] {e}")

            save_omron_config(dev_mac, dev_name)
            publish_omron_event({
                "status": "paired",
                "mac": dev_mac,
                "name": dev_name,
                "message": f"Tensimeter {dev_name} ({dev_mac}) berhasil di-pair & di-trust! Siap digunakan."
            })

            if collector.records:
                latest = sorted(collector.records, key=lambda r: (r["datetime"], r["seq"]))[-1]
                publish_omron_event({
                    "status": "done",
                    "target_mode": "tensi_omron",
                    "sys": latest["sys"],
                    "dia": latest["dia"],
                    "pulse": latest["pulse"],
                    "map": latest["map"],
                    "mac": dev_mac,
                    "name": dev_name,
                    "measured_at": latest["measured_at"],
                    "raw_meta": {
                        "packets_count": len(collector.records),
                        "raw_packets": collector.raw_packets,
                        "status_flags": latest["status_flags"]
                    }
                })

        except Exception as e:
            print(f"[OMRON PAIR ERR] {e}")
            publish_omron_event({
                "status": "pair_error",
                "message": f"Gagal melakukan pairing ke Omron: {e}. Pastikan layar tensimeter menampilkan '-P-' lalu coba lagi."
            })
        finally:
            omron_busy = False


async def handle_omron_measure_task():
    global omron_busy, omron_cancel_requested
    if not HAS_BLEAK:
        publish_omron_event({
            "status": "error",
            "target_mode": "tensi_omron",
            "message": "Library Bleak BLE tidak tersedia pada perangkat."
        })
        return

    cfg = load_omron_config()
    target_mac = (cfg.get("mac") or DEFAULT_OMRON_MAC).strip().upper()
    total_wait_sec = 90

    async with ble_adapter_lock:
        omron_busy = True
        omron_cancel_requested = False
        try:
            start_ts = time.time()

            while True:
                elapsed = int(time.time() - start_ts)
                remaining = max(0, total_wait_sec - elapsed)
                if omron_cancel_requested:
                    return

                if remaining <= 0:
                    publish_omron_event({
                        "status": "error",
                        "target_mode": "tensi_omron",
                        "message": (
                            f"Tensimeter Omron ({target_mac}) belum mengirim data. "
                            "Pastikan tensimeter dinyalakan dan tombol START/STOP telah ditekan."
                        )
                    })
                    return

                found_holder = [None, None]
                found_event = asyncio.Event()

                def _on_detect(device, adv_data):
                    if not found_holder[0] and is_omron_ble_device(device, adv_data, target_mac=target_mac):
                        found_holder[0] = device
                        found_holder[1] = adv_data
                        found_event.set()

                scanner = BleakScanner(detection_callback=_on_detect)
                await scanner.start()
                try:
                    while not found_event.is_set():
                        if omron_cancel_requested:
                            await scanner.stop()
                            return
                        elapsed = int(time.time() - start_ts)
                        remaining = max(0, total_wait_sec - elapsed)
                        if remaining <= 0:
                            break
                        pct = min(80, int((elapsed / float(total_wait_sec)) * 80))
                        publish_omron_event({
                            "status": "scanning",
                            "target_mode": "tensi_omron",
                            "remaining": remaining,
                            "progress": pct,
                            "stage": "waiting_adv",
                            "message": (
                                f"Menunggu sinyal Tensimeter Omron HEM-7156T ({target_mac})... "
                                "Silakan tekan START/STOP pada tensimeter."
                            )
                        })
                        try:
                            await asyncio.wait_for(found_event.wait(), timeout=1.0)
                        except asyncio.TimeoutError:
                            pass
                finally:
                    try:
                        await scanner.stop()
                    except Exception:
                        pass

                if omron_cancel_requested:
                    return
                if not found_holder[0]:
                    continue

                dev = found_holder[0]
                adv = found_holder[1]
                dev_mac = dev.address.upper()
                dev_name = dev.name or (adv.local_name if adv else None) or cfg.get("name") or DEFAULT_OMRON_NAME

                elapsed = int(time.time() - start_ts)
                remaining = max(1, total_wait_sec - elapsed)
                publish_omron_event({
                    "status": "scanning",
                    "target_mode": "tensi_omron",
                    "remaining": remaining,
                    "progress": 88,
                    "stage": "connecting",
                    "message": f"Sinyal {dev_name} ({dev_mac}) terdeteksi! Mengunduh hasil tekanan darah..."
                })

                collector = OmronMeasurementCollector()
                try:
                    async with BleakClient(dev, timeout=18.0) as client:
                        try:
                            if not client.is_paired:
                                await client.pair()
                        except Exception:
                            pass
                        subprocess.run(["bluetoothctl", "trust", dev_mac], capture_output=True, timeout=4)

                        await client.start_notify(UUID_BP_MEASUREMENT, collector.notification_handler)

                        wait_loops = 30
                        racp_requested = False
                        for step_i in range(wait_loops):
                            if omron_cancel_requested or not client.is_connected:
                                break
                            if collector.records and (time.time() - collector.last_packet_ts) >= 1.8:
                                break
                            if step_i == 14 and not collector.records and not racp_requested:
                                racp_requested = True
                                await sync_omron_current_time(client)
                                try:
                                    racp_char = client.services.get_characteristic(UUID_RACP)
                                    if racp_char:
                                        await client.write_gatt_char(UUID_RACP, b"\x01\x01", response=True)
                                except Exception:
                                    pass
                            await asyncio.sleep(0.25)

                        if client.is_connected and not racp_requested:
                            await sync_omron_current_time(client)

                        try:
                            if client.is_connected:
                                await client.stop_notify(UUID_BP_MEASUREMENT)
                        except Exception:
                            pass

                except Exception as e:
                    print(f"[OMRON CONN INFO] {e}")

                save_omron_config(dev_mac, dev_name)

                if collector.records:
                    latest = sorted(collector.records, key=lambda r: (r["datetime"], r["seq"]))[-1]
                    publish_omron_event({
                        "status": "done",
                        "target_mode": "tensi_omron",
                        "sys": latest["sys"],
                        "dia": latest["dia"],
                        "pulse": latest["pulse"],
                        "map": latest["map"],
                        "mac": dev_mac,
                        "name": dev_name,
                        "measured_at": latest["measured_at"],
                        "raw_meta": {
                            "packets_count": len(collector.records),
                            "raw_packets": collector.raw_packets,
                            "status_flags": latest["status_flags"]
                        }
                    })
                    return

                elapsed = int(time.time() - start_ts)
                remaining = max(0, total_wait_sec - elapsed)
                if remaining > 12:
                    publish_omron_event({
                        "status": "scanning",
                        "target_mode": "tensi_omron",
                        "remaining": remaining,
                        "progress": 50,
                        "stage": "waiting_measurement",
                        "message": (
                            "Tensimeter Omron terhubung, namun belum ada rekaman pengukuran baru. "
                            "Silakan pasang manset dan tekan tombol START/STOP pada tensimeter..."
                        )
                    })
                    await asyncio.sleep(3.5)
                else:
                    publish_omron_event({
                        "status": "error",
                        "target_mode": "tensi_omron",
                        "message": (
                            "Tensimeter Omron terhubung, tetapi tidak ada data pengukuran baru yang dikirim. "
                            "Lakukan pengukuran tekanan darah baru lalu ulangi."
                        )
                    })
                    return

        except Exception as e:
            print(f"[OMRON MEASURE ERR] {e}")
            publish_omron_event({
                "status": "error",
                "target_mode": "tensi_omron",
                "message": f"Gagal membaca Tensimeter Omron: {e}"
            })
        finally:
            omron_busy = False


# ==============================================================================
# TIMBANGAN BERAT BADAN BLE (eufy T9120 — BC:0F:B7:1B:6E:B0)
# ==============================================================================
async def handle_weight_capture_task():
    """
    Membaca berat badan (kg) dari timbangan BLE eufy T9120 (MAC default BC:0F:B7:1B:6E:B0).
    Mendukung pembacaan paket 0xCF melalui notifikasi GATT 0xFFF4 (Service 0xFFF0)
    sekaligus pemantauan Manufacturer Data iklan BLE agar cepat & andal.
    """
    global anthro_busy, anthro_cancel_requested
    if not HAS_BLEAK:
        publish_ble_error("berat_badan", "Library Bleak BLE tidak tersedia pada perangkat.")
        return
    if omron_busy:
        publish_ble_error("berat_badan", "Adapter Bluetooth sedang digunakan oleh Tensimeter Omron.")
        return

    cfg = load_weight_config()
    target_mac = (cfg.get("mac") or DEFAULT_WEIGHT_MAC).strip().upper()
    total_wait_sec = 45

    async with ble_adapter_lock:
        anthro_busy = True
        anthro_cancel_requested = False
        try:
            start_ts = time.time()
            publish_scanning_progress(
                "berat_badan",
                f"Silakan naik ke atas timbangan {cfg['name']} ({target_mac}) agar timbangan menyala & mengirim sinyal...",
                remaining=total_wait_sec,
                progress=15
            )

            found_holder = [None, None]
            found_event = asyncio.Event()
            final_result = {"weight": None, "raw_hex": "", "mac": target_mac, "name": cfg["name"]}
            live_samples = []
            last_ui_push = [0.0]

            def _record_live_or_final(w_kg: float, is_final: bool, raw_hex: str, dev_mac: str, dev_name: str):
                if w_kg <= 0.0:
                    return
                live_samples.append(w_kg)
                if len(live_samples) > 12:
                    live_samples.pop(0)

                # Fallback kestabilan bila 8 sampel berturut-turut >= 2.0 kg memiliki selisih <= 0.05 kg
                stable_by_series = False
                if len(live_samples) >= 8 and w_kg >= 2.0:
                    tail = live_samples[-8:]
                    if (max(tail) - min(tail)) <= 0.05:
                        stable_by_series = True

                if (is_final or stable_by_series) and w_kg >= 2.0:
                    final_result["weight"] = w_kg
                    final_result["raw_hex"] = raw_hex
                    final_result["mac"] = dev_mac
                    final_result["name"] = dev_name
                else:
                    now_t = time.time()
                    if now_t - last_ui_push[0] >= 0.35:
                        last_ui_push[0] = now_t
                        publish_scanning_progress(
                            "berat_badan",
                            f"Menimbang: {w_kg:.2f} kg — berdiri tenang hingga angka terkunci...",
                            remaining=max(1, total_wait_sec - int(now_t - start_ts)),
                            progress=72
                        )

            def _on_detect(device, adv_data):
                if is_weight_ble_device(device, adv_data, target_mac=target_mac):
                    d_mac = (device.address or target_mac).upper()
                    d_name = device.name or (adv_data.local_name if adv_data else None) or cfg["name"]
                    adv_w = extract_eufy_adv_weight(adv_data)
                    if adv_w and not adv_w.get("overloaded"):
                        _record_live_or_final(
                            adv_w["weight_kg"],
                            adv_w["is_final"],
                            adv_w["raw_hex"],
                            d_mac,
                            d_name
                        )
                    if not found_holder[0]:
                        found_holder[0] = device
                        found_holder[1] = adv_data
                        found_event.set()

            scanner = BleakScanner(detection_callback=_on_detect)
            await scanner.start()
            try:
                while not found_event.is_set() and final_result["weight"] is None:
                    if anthro_cancel_requested:
                        return
                    elapsed = int(time.time() - start_ts)
                    remaining = max(0, total_wait_sec - elapsed)
                    if remaining <= 0:
                        break
                    if int(elapsed) % 3 == 0:
                        publish_scanning_progress(
                            "berat_badan",
                            f"Menunggu timbangan {cfg['name']} ({target_mac}) aktif... Silakan injak timbangan.",
                            remaining=remaining,
                            progress=min(60, 15 + elapsed)
                        )
                    try:
                        await asyncio.wait_for(found_event.wait(), timeout=0.6)
                    except asyncio.TimeoutError:
                        pass
            finally:
                try:
                    await scanner.stop()
                except Exception:
                    pass

            if anthro_cancel_requested:
                return

            if final_result["weight"] is not None:
                save_weight_config(final_result["mac"], final_result["name"])
                publish_measurement("berat_badan", final_result["weight"], {
                    "source": "eufy_t9120_ble",
                    "mac": final_result["mac"],
                    "device_name": final_result["name"],
                    "raw_hex": final_result["raw_hex"]
                })
                return

            if not found_holder[0]:
                publish_ble_error(
                    "berat_badan",
                    f"Timbangan BLE {cfg['name']} ({target_mac}) tidak terdeteksi. Pastikan pasien sudah menginjak timbangan hingga layar timbangan menyala, atau gunakan Input Manual."
                )
                return

            dev = found_holder[0]
            adv = found_holder[1]
            dev_mac = (dev.address or target_mac).upper()
            dev_name = dev.name or (adv.local_name if adv else None) or cfg["name"]

            publish_scanning_progress(
                "berat_badan",
                f"Terhubung ke {dev_name} ({dev_mac})! Berdiri tenang di atas timbangan hingga angka terkunci...",
                remaining=max(5, total_wait_sec - int(time.time() - start_ts)),
                progress=78
            )

            def _gatt_notify_handler(_sender, data: bytearray):
                b = bytes(data)
                print(f"[WEIGHT BLE] Paket masuk ({len(b)}B): {b.hex()}")
                eufy_pkt = parse_eufy_t9120_frame(b)
                if eufy_pkt:
                    if eufy_pkt["overloaded"]:
                        return
                    _record_live_or_final(
                        eufy_pkt["weight_kg"],
                        eufy_pkt["is_final"],
                        eufy_pkt["raw_hex"],
                        dev_mac,
                        dev_name
                    )
                    return
                gen = parse_generic_ble_weight(b)
                if gen and gen["val"] > 0:
                    _record_live_or_final(gen["val"], gen["stable"], gen["raw_hex"], dev_mac, dev_name)

            try:
                async with BleakClient(dev, timeout=16.0) as client:
                    subprocess.run(["bluetoothctl", "trust", dev_mac], capture_output=True, timeout=4)
                    if mqtt_client:
                        mqtt_client.publish(MQTT_STATUS_TOPIC, "connected_ble_scale")

                    subscribed_uuids = []
                    for cand_uuid in (EUFY_NOTIFY_UUID, EUFY_ALT_NOTIFY_UUID, STD_WEIGHT_UUID, STD_BODY_COMP_UUID):
                        ch = client.services.get_characteristic(cand_uuid)
                        if ch and ("notify" in ch.properties or "indicate" in ch.properties):
                            try:
                                await client.start_notify(cand_uuid, _gatt_notify_handler)
                                subscribed_uuids.append(cand_uuid)
                            except Exception as sub_e:
                                print(f"[WEIGHT SUB WARN] {cand_uuid}: {sub_e}")

                    if not subscribed_uuids:
                        for srv in client.services:
                            for ch in srv.characteristics:
                                if "notify" in ch.properties or "indicate" in ch.properties:
                                    try:
                                        await client.start_notify(ch.uuid, _gatt_notify_handler)
                                        subscribed_uuids.append(ch.uuid)
                                    except Exception:
                                        pass

                    print(f"[WEIGHT BLE] Subscribed ke {subscribed_uuids} pada {dev_name} ({dev_mac})")

                    while final_result["weight"] is None:
                        if anthro_cancel_requested or not client.is_connected:
                            break
                        if (time.time() - start_ts) >= total_wait_sec:
                            break
                        await asyncio.sleep(0.25)

                    for suuid in subscribed_uuids:
                        try:
                            if client.is_connected:
                                await client.stop_notify(suuid)
                        except Exception:
                            pass
            except Exception as conn_e:
                print(f"[WEIGHT CONN INFO] {conn_e}")
                # Jika koneksi GATT terputus tetapi timbangan masih mengirim iklan final 0xCF, pindai singkat 5 detik
                if final_result["weight"] is None and not anthro_cancel_requested:
                    fb_scanner = BleakScanner(detection_callback=_on_detect)
                    await fb_scanner.start()
                    try:
                        for _ in range(10):
                            if final_result["weight"] is not None or anthro_cancel_requested:
                                break
                            await asyncio.sleep(0.5)
                    finally:
                        try:
                            await fb_scanner.stop()
                        except Exception:
                            pass

            if anthro_cancel_requested:
                return

            # Jika pasien turun tepat setelah stabil (>= 4 sampel stabil >= 2.0 kg dalam rentang <= 0.1 kg)
            if final_result["weight"] is None and len(live_samples) >= 4:
                tail = [x for x in live_samples[-4:] if x >= 2.0]
                if len(tail) == 4 and (max(tail) - min(tail)) <= 0.10:
                    final_result["weight"] = round(sum(tail) / 4.0, 2)
                    final_result["mac"] = dev_mac
                    final_result["name"] = dev_name

            if final_result["weight"] is not None:
                save_weight_config(final_result["mac"], final_result["name"])
                publish_measurement("berat_badan", final_result["weight"], {
                    "source": "eufy_t9120_ble",
                    "mac": final_result["mac"],
                    "device_name": final_result["name"],
                    "raw_hex": final_result["raw_hex"]
                })
            else:
                publish_ble_error(
                    "berat_badan",
                    "Angka berat badan belum terkunci stabil. Silakan berdiri tenang di tengah timbangan hingga angka berhenti berkedip, lalu coba lagi."
                )

        except Exception as e:
            publish_ble_error("berat_badan", f"Gagal membaca timbangan BLE: {e}")
        finally:
            anthro_busy = False


# ==============================================================================
# ALAT UKUR TINGGI BADAN BLE (bleScaleHeight — DC:B4:D9:8C:4C:1E)
# ==============================================================================
async def handle_height_capture_task():
    """
    Membaca tinggi badan (cm) dari stadiometer ultrasonik BLE ESP32-C3 (bleScaleHeight,
    MAC default DC:B4:D9:8C:4C:1E, Service 4fafc201..., Characteristic beb5483e...).
    """
    global anthro_busy, anthro_cancel_requested
    if not HAS_BLEAK:
        publish_ble_error("tinggi_badan", "Library Bleak BLE tidak tersedia pada perangkat.")
        return
    if omron_busy:
        publish_ble_error("tinggi_badan", "Adapter Bluetooth sedang digunakan oleh Tensimeter Omron.")
        return

    cfg = load_height_config()
    target_mac = (cfg.get("mac") or DEFAULT_HEIGHT_MAC).strip().upper()
    target_name = cfg.get("name") or DEFAULT_HEIGHT_NAME
    total_wait_sec = 40

    async with ble_adapter_lock:
        anthro_busy = True
        anthro_cancel_requested = False
        try:
            start_ts = time.time()
            publish_scanning_progress(
                "tinggi_badan",
                f"Mencari alat ukur tinggi badan {target_name} ({target_mac})...",
                remaining=total_wait_sec,
                progress=20
            )

            found_holder = [None, None]
            found_event = asyncio.Event()

            def _on_detect(device, adv_data):
                if not found_holder[0] and is_height_ble_device(device, adv_data, target_mac=target_mac, target_name=target_name):
                    found_holder[0] = device
                    found_holder[1] = adv_data
                    found_event.set()

            scanner = BleakScanner(detection_callback=_on_detect)
            await scanner.start()
            try:
                for _ in range(20):
                    if anthro_cancel_requested or found_event.is_set():
                        break
                    await asyncio.sleep(0.5)
            finally:
                try:
                    await scanner.stop()
                except Exception:
                    pass

            if anthro_cancel_requested:
                return

            if not found_holder[0]:
                publish_ble_error(
                    "tinggi_badan",
                    f"Alat ukur tinggi badan {target_name} ({target_mac}) tidak terdeteksi. Pastikan unit ESP32-C3 menyala atau gunakan Input Manual."
                )
                return

            dev = found_holder[0]
            adv = found_holder[1]
            dev_mac = (dev.address or target_mac).upper()
            dev_name = dev.name or (adv.local_name if adv else None) or target_name

            publish_scanning_progress(
                "tinggi_badan",
                f"Terhubung ke {dev_name} ({dev_mac})! Minta pasien berdiri tegak lalu tekan Tombol 1 (UKUR / HOLD) pada alat tinggi badan...",
                remaining=max(5, total_wait_sec - int(time.time() - start_ts)),
                progress=70
            )

            captured = {"height_cm": None, "raw_str": ""}

            def _height_notify_cb(_sender, data: bytearray):
                try:
                    s = data.decode("utf-8", errors="ignore").strip()
                    val = round(float(s), 1)
                    print(f"[HEIGHT BLE NOTIFY] {dev_name} ({dev_mac}): '{s}' -> {val} cm")
                    if 20.0 <= val <= 260.0:
                        captured["height_cm"] = val
                        captured["raw_str"] = s
                except Exception as parse_e:
                    print(f"[HEIGHT PARSE WARN] {parse_e}")

            async with BleakClient(dev, timeout=16.0) as client:
                subprocess.run(["bluetoothctl", "trust", dev_mac], capture_output=True, timeout=4)
                await client.start_notify(HEIGHT_CHAR_UUID, _height_notify_cb)

                # Tunggu notifikasi HOLD / STABIL dari ESP32-C3
                wait_steps = int(max(10, total_wait_sec - int(time.time() - start_ts)) * 4)
                for step_i in range(wait_steps):
                    if anthro_cancel_requested or not client.is_connected:
                        break
                    if captured["height_cm"] is not None:
                        break
                    # Jika setelah 2 detik belum ada notify, cek nilai READ bila operator sudah mengunci HOLD sebelumnya
                    if step_i == 8 and captured["height_cm"] is None:
                        try:
                            raw_read = await client.read_gatt_char(HEIGHT_CHAR_UUID)
                            s_read = raw_read.decode("utf-8", errors="ignore").strip()
                            v_read = round(float(s_read), 1)
                            if 30.0 <= v_read <= 260.0:
                                print(f"[HEIGHT BLE READ] Nilai HOLD tersedia: {v_read} cm")
                                captured["height_cm"] = v_read
                                captured["raw_str"] = s_read
                                break
                        except Exception:
                            pass
                    await asyncio.sleep(0.25)

                try:
                    if client.is_connected:
                        await client.stop_notify(HEIGHT_CHAR_UUID)
                except Exception:
                    pass

            if anthro_cancel_requested:
                return

            save_height_config(dev_mac, dev_name)

            if captured["height_cm"] is not None:
                publish_measurement("tinggi_badan", captured["height_cm"], {
                    "source": "esp32c3_height_ble",
                    "mac": dev_mac,
                    "device_name": dev_name,
                    "raw_str": captured["raw_str"]
                })
            else:
                publish_ble_error(
                    "tinggi_badan",
                    "Belum menerima angka penguncian tinggi badan. Pastikan pasien berdiri di bawah sensor lalu tekan Tombol 1 (UKUR/HOLD) pada alat tinggi badan."
                )

        except Exception as e:
            publish_ble_error("tinggi_badan", f"Gagal membaca sensor tinggi BLE: {e}")
        finally:
            anthro_busy = False


# ==============================================================================
# PAIRING & CEK KONEKSI TIMBANGAN / TINGGI BADAN DARI MENU PENGATURAN
# ==============================================================================
async def handle_anthro_pair_check_task(device_kind: str, requested_mac=None):
    """
    Melakukan pemindaian aktif, Trust/Pairing BlueZ, serta verifikasi karakteristik GATT
    untuk 'weight' (eufy T9120) atau 'height' (bleScaleHeight) dari halaman Pengaturan.
    """
    global anthro_busy, anthro_cancel_requested
    if not HAS_BLEAK:
        publish_anthro_event({
            "kind": device_kind,
            "status": "error",
            "message": "Library Bleak BLE tidak tersedia pada container."
        })
        return
    if omron_busy:
        publish_anthro_event({
            "kind": device_kind,
            "status": "error",
            "message": "Adapter Bluetooth sedang digunakan oleh Tensimeter Omron."
        })
        return

    is_weight = (device_kind == "weight")
    cfg = load_weight_config() if is_weight else load_height_config()
    target_mac = (requested_mac or cfg.get("mac") or (DEFAULT_WEIGHT_MAC if is_weight else DEFAULT_HEIGHT_MAC)).strip().upper()
    label = f"Timbangan {cfg['name']}" if is_weight else f"Alat Tinggi Badan {cfg['name']}"

    async with ble_adapter_lock:
        anthro_busy = True
        anthro_cancel_requested = False
        try:
            hint = (
                "Injak sebentar timbangan eufy T9120 agar layar LED timbangan menyala..."
                if is_weight else
                "Pastikan unit ESP32-C3 (bleScaleHeight) dalam keadaan menyala..."
            )
            publish_anthro_event({
                "kind": device_kind,
                "status": "scanning",
                "mac": target_mac,
                "message": f"Memindai {label} ({target_mac})... {hint}"
            })

            found_holder = [None, None]
            found_event = asyncio.Event()

            def _on_detect(device, adv_data):
                if found_holder[0]:
                    return
                if is_weight and is_weight_ble_device(device, adv_data, target_mac=target_mac if requested_mac else None):
                    found_holder[0] = device
                    found_holder[1] = adv_data
                    found_event.set()
                elif (not is_weight) and is_height_ble_device(device, adv_data, target_mac=target_mac if requested_mac else None, target_name=cfg.get("name")):
                    found_holder[0] = device
                    found_holder[1] = adv_data
                    found_event.set()

            scanner = BleakScanner(detection_callback=_on_detect)
            await scanner.start()
            try:
                for _ in range(28):  # hingga 14 detik
                    if anthro_cancel_requested or found_event.is_set():
                        break
                    await asyncio.sleep(0.5)
            finally:
                try:
                    await scanner.stop()
                except Exception:
                    pass

            if not found_holder[0]:
                fail_hint = (
                    f"Timbangan {cfg['name']} ({target_mac}) belum terdeteksi. Injak timbangan sebentar agar Bluetooth-nya aktif menyala, lalu klik Scan & Cek Koneksi lagi."
                    if is_weight else
                    f"Alat Ukur Tinggi {cfg['name']} ({target_mac}) belum terdeteksi. Pastikan daya ESP32-C3 menyala dan layar OLED tampil, lalu coba lagi."
                )
                publish_anthro_event({
                    "kind": device_kind,
                    "status": "error",
                    "mac": target_mac,
                    "message": fail_hint
                })
                return

            dev = found_holder[0]
            adv = found_holder[1]
            dev_mac = (dev.address or target_mac).upper()
            dev_name = dev.name or (adv.local_name if adv else None) or cfg["name"]
            rssi = getattr(adv, "rssi", None)

            publish_anthro_event({
                "kind": device_kind,
                "status": "scanning",
                "mac": dev_mac,
                "name": dev_name,
                "message": f"Ditemukan {dev_name} ({dev_mac}). Memverifikasi layanan GATT & menyimpan Trust..."
            })

            detail_info = ""
            battery_pct = None
            sample_val = None

            async with BleakClient(dev, timeout=15.0) as client:
                subprocess.run(["bluetoothctl", "trust", dev_mac], capture_output=True, timeout=4)

                if is_weight:
                    ch_notify = client.services.get_characteristic(EUFY_NOTIFY_UUID) or client.services.get_characteristic(STD_WEIGHT_UUID)
                    ch_batt = client.services.get_characteristic(UUID_BATTERY_LEVEL)
                    if ch_batt and "read" in ch_batt.properties:
                        try:
                            bb = await client.read_gatt_char(UUID_BATTERY_LEVEL)
                            if bb and len(bb) >= 1:
                                battery_pct = int(bb[0])
                        except Exception:
                            pass
                    srv_txt = "Service 0xFFF0 / Notify 0xFFF4 siap" if ch_notify else "GATT terhubung"
                    batt_txt = f" • Baterai {battery_pct}%" if battery_pct is not None else ""
                    rssi_txt = f" • RSSI {rssi} dBm" if rssi is not None else ""
                    detail_info = f"{srv_txt}{batt_txt}{rssi_txt}"
                    save_weight_config(dev_mac, dev_name, {"battery": battery_pct})
                else:
                    ch_h = client.services.get_characteristic(HEIGHT_CHAR_UUID)
                    if ch_h and "read" in ch_h.properties:
                        try:
                            hb = await client.read_gatt_char(HEIGHT_CHAR_UUID)
                            hs = hb.decode("utf-8", errors="ignore").strip()
                            if hs:
                                sample_val = hs
                        except Exception:
                            pass
                    val_txt = f" • Nilai saat ini: {sample_val} cm" if sample_val is not None else ""
                    rssi_txt = f" • RSSI {rssi} dBm" if rssi is not None else ""
                    detail_info = f"UUID beb5483e... siap (READ/NOTIFY){val_txt}{rssi_txt}"
                    save_height_config(dev_mac, dev_name, {"last_value": sample_val})

            publish_anthro_event({
                "kind": device_kind,
                "status": "connected",
                "mac": dev_mac,
                "name": dev_name,
                "battery": battery_pct,
                "sample_value": sample_val,
                "rssi": rssi,
                "message": f"{dev_name} ({dev_mac}) terhubung & siap digunakan! ({detail_info})"
            })

        except Exception as e:
            print(f"[ANTHRO CHECK ERR] ({device_kind}): {e}")
            publish_anthro_event({
                "kind": device_kind,
                "status": "error",
                "mac": target_mac,
                "message": f"Gagal terhubung ke {label} ({target_mac}): {e}"
            })
        finally:
            anthro_busy = False


def on_connect(client, userdata, flags, reason_code, properties=None):
    print(
        f"[BLE MQTT] Terhubung ke Broker ({reason_code}). Subscribe ke "
        f"{MQTT_CMD_TOPIC}, {MQTT_OMRON_CMD_TOPIC}, {MQTT_ANTHRO_CMD_TOPIC}, {MQTT_STOP_TOPIC}"
    )
    client.subscribe(MQTT_CMD_TOPIC)
    client.subscribe(MQTT_OMRON_CMD_TOPIC)
    client.subscribe(MQTT_ANTHRO_CMD_TOPIC)
    client.subscribe(MQTT_STOP_TOPIC)


def on_message(client, userdata, msg):
    global omron_cancel_requested, anthro_cancel_requested
    topic = msg.topic
    payload_str = msg.payload.decode("utf-8", errors="ignore").strip()

    if topic == MQTT_STOP_TOPIC:
        omron_cancel_requested = True
        anthro_cancel_requested = True
        return

    if topic == MQTT_OMRON_CMD_TOPIC:
        try:
            data = json.loads(payload_str) if payload_str.startswith("{") else {"cmd": payload_str}
        except Exception:
            data = {"cmd": payload_str}

        cmd = data.get("cmd", "start")
        if cmd == "stop":
            omron_cancel_requested = True
            return

        if main_loop is None:
            return

        if omron_busy:
            omron_cancel_requested = True

        if cmd == "pair":
            req_mac = data.get("mac")
            asyncio.run_coroutine_threadsafe(handle_omron_pair_task(req_mac), main_loop)
        elif cmd == "start":
            asyncio.run_coroutine_threadsafe(handle_omron_measure_task(), main_loop)
        return

    if topic == MQTT_ANTHRO_CMD_TOPIC:
        try:
            data = json.loads(payload_str) if payload_str.startswith("{") else {"cmd": payload_str}
        except Exception:
            data = {"cmd": payload_str}

        cmd = data.get("cmd", "")
        req_mac = data.get("mac")
        if main_loop is None:
            return
        if anthro_busy:
            anthro_cancel_requested = True

        if cmd == "check_weight":
            asyncio.run_coroutine_threadsafe(handle_anthro_pair_check_task("weight", req_mac), main_loop)
        elif cmd == "check_height":
            asyncio.run_coroutine_threadsafe(handle_anthro_pair_check_task("height", req_mac), main_loop)
        elif cmd == "measure_weight":
            asyncio.run_coroutine_threadsafe(handle_weight_capture_task(), main_loop)
        elif cmd == "measure_height":
            asyncio.run_coroutine_threadsafe(handle_height_capture_task(), main_loop)
        return

    if topic == MQTT_CMD_TOPIC:
        if main_loop is None:
            return
        if anthro_busy:
            anthro_cancel_requested = True
        if payload_str == "6":
            asyncio.run_coroutine_threadsafe(handle_weight_capture_task(), main_loop)
        elif payload_str == "5":
            asyncio.run_coroutine_threadsafe(handle_height_capture_task(), main_loop)


async def main():
    global mqtt_client, main_loop, ble_adapter_lock
    main_loop = asyncio.get_running_loop()
    ble_adapter_lock = asyncio.Lock()

    mqtt_client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    mqtt_client.on_connect = on_connect
    mqtt_client.on_message = on_message

    while True:
        try:
            mqtt_client.connect(MQTT_BROKER, MQTT_PORT, 60)
            mqtt_client.loop_start()
            break
        except Exception as e:
            print(f"[BLE] Menunggu MQTT broker: {e}")
            await asyncio.sleep(3)

    if not HAS_BLEAK:
        print("[BLE] Library bleak tidak tersedia; layanan BLE pasif.")
    else:
        om_cfg = load_omron_config()
        w_cfg = load_weight_config()
        h_cfg = load_height_config()
        print(
            f"[BLE] Layanan BLE siap — Omron ({om_cfg['mac']}), "
            f"Timbangan {w_cfg['name']} ({w_cfg['mac']}), "
            f"Tinggi {h_cfg['name']} ({h_cfg['mac']})."
        )

    while True:
        await asyncio.sleep(30)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
