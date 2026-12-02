# MEDISYN — Medical System Integration (FTC UDINUS)

Platform koper pemeriksaan kesehatan portabel terpadu dari **Fakultas Teknologi Cerdas (FTC) — Universitas Dian Nuswantoro (UDINUS)** yang menggabungkan antarmuka layar sentuh modern **AKM** (`Flask-SocketIO` + `PostgreSQL 15` + `Mosquitto MQTT` + `Adminer` + `API Puskesmas/Dinkes`) dengan **3 Klip Sensor Jari jalur I2C** (`SENSOR 1: AS7265x 18-Channel`, `SENSOR 2: MAX30102`, `SENSOR 3: MLX90614`) serta ekosistem perangkat nirkabel **Bluetooth Low Energy (BLE)** di atas **Docker**.

## Buku Panduan Penggunaan
- **PDF Panduan Lengkap Perangkat Fisik & Menu Aplikasi (14 Halaman A4)**: [`panduan/Panduan_Penggunaan_MEDISYN.pdf`](panduan/Panduan_Penggunaan_MEDISYN.pdf) — mencakup foto bagian koper, 3 klip sensor jari (`SENSOR 1/2/3`), pemasangan konektor ulir, cara menyalakan & mematikan daya 2 tahap, serta *screenshot* seluruh menu beserta kegunaan dan cara menggunakannya.
- **Konteks Proyek & Arsitektur Teknis**: [`.agents/rules/medisyn-project-context.md`](.agents/rules/medisyn-project-context.md)
- **Riwayat Pengembangan & Handoff Multi-PC**: [`HANDOFF_CHAT_HISTORY.md`](HANDOFF_CHAT_HISTORY.md)

## Fitur Utama
1. **Antarmuka Layar Sentuh Kiosk (`1024x600`)**:
   - Login multi-role (`admin` & `operator`), *Touch Virtual Keyboard* otomatis (QWERTY & Numpad), *minimize* sidebar dengan ikon **`M`**, serta penguncian menu navigasi otomatis selama sesi pengukuran berjalan (`.sidebar.session-locked`).
   - Registrasi pasien dengan *autocomplete* Provinsi/Kecamatan/Kelurahan, alur konfirmasi kartu hasil (`Ulang` / `Selesai` dengan penanda tombol *grey*), riwayat & grafik tren `Chart.js`, ekspor CSV, pengiriman email, dan sinkronisasi API Puskesmas/Dinkes.
2. **9 Parameter Pemeriksaan Terintegrasi**:
   - **Spektroskopi Optik 18-Kanal (`AS7265x`, I2C `0x49`, `@ ~3.4 Hz` + Filter IQR + L2 Norm)**: Gula Darah, Kolesterol Total, dan Asam Urat (mendukung ukur tunggal maupun **Paket Cepat Spektro 3-in-1**).
   - **Tekanan Darah (`SYS/DIA` & `Pulse`) — 2 Metode & Mode Pembanding**:
     1. **Tensimeter BLE Omron HEM-7156T (`00:5F:BF:E2:25:DC` / `BLEsmart`, Service `0x1810` / Char `0x2A35`)**: Akuisisi otomatis dari manset lengan disertai pengisian otomatis kartu Detak Jantung (`BPM`) dan fitur **Scan & Pairing (`-P-`)** langsung dari web.
     2. **Sensor Optik PPG (`MAX30102`, I2C `0x57`)**: Estimasi non-manset berbasis *Pulse Wave Analysis*, lengkap dengan fitur **Pembanding Ganda (Omron vs Sensor)** dalam satu sesi.
   - **Oximeter (`MAX30102`, I2C `0x57`)**: SpO2 (`%`) & Detak Jantung (`BPM`) (ukur tunggal maupun **Paket Cepat Oximeter 3-in-1**).
   - **Termometer Inframerah (`MLX90614`, I2C `0x5A`)**: Suhu Tubuh (`°C`).
   - **Antropometri BLE / Manual**:
     - **Tinggi Badan (`cm`)**: Terhubung nirkabel ke stadiometer ultrasonik **`bleScaleHeight`** (`ESP32-C3 Super Mini + HC-SR04 + OLED 0.91" + 3 Push Button`, firmware di [`firmware/esp32c3_height_ble/`](firmware/esp32c3_height_ble/)) atau input manual.
     - **Berat Badan (`kg`)**: Terhubung ke timbangan digital BLE atau input manual.
3. **Cetak Struk Nirkabel POS Printer 58 MP58 (`RPP02N` BLE & USB)**:
   - Pencetakan struk termal ESC/POS langsung via Bluetooth Low Energy ke **`RPP02N`** (MAC default `DC:0D:51:61:2D:52`, tanpa PIN klasik) dengan *fallback* otomatis ke USB (`0x0416:0x5011`).
4. **Kalibrasi Offset, Ground-Truth, & Pipeline Machine Learning**:
   - Penyimpanan matriks sampel mentah (`raw_sensor_data`), input nilai pembanding standar (*Ground-Truth*), **Auto-Kalibrasi Tensi & BPM dari Data Omron**, ekspor dataset CSV/JSON, serta pelatihan ulang model ML (`RandomForest + Ridge`) langsung dari menu **Evaluasi AI**.

## Akun Default & Akses Unit
- **Administrator**: `admin` / `admin123`
- **Operator**: `operator` / `operator123`
- **Unit Raspberry Pi Aktif**: `http://192.168.100.166:5000` (SSH: `admin@192.168.100.166`)
- **Adminer (GUI Database)**: `http://192.168.100.166:8080` (System: `PostgreSQL`, Server: `db`, Username: `admin`, Password: `akmv2_udinus_password`, Database: `health_monitoring_db`)

## Cara Menjalankan (Docker)
```bash
cd akmv2
docker compose up -d --build
```
