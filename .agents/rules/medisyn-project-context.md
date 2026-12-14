# Konteks Proyek MEDISYN (AKMv2)

Dokumen aturan konteks otomatis untuk Google Antigravity saat membuka workspace `akmv2` di PC mana pun.

## 1. Identitas & Arsitektur Sistem
- **Nama Sistem**: **MEDISYN** (*Medical System Integration* — pengembangan lanjutan penggabungan UI/fitur lengkap `AKM` dengan engine sensor I2C `Kopersakti-UDINUS`, tanpa logo Dinkes).
- **Repositori GitHub**: `https://github.com/arivanhi/akmv2.git` (branch utama: `main`).
- **Perangkat Target (Live Raspberry Pi)**:
  - Model: Raspberry Pi 5 (8GB RAM), OS Debian 13 (Trixie) arm64, layar sentuh 7" `QDTECH MPI7002` (`1024x600`).
  - Host / SSH: `admin@192.168.100.166` (sebelumnya sempat `192.168.100.19`, password: `admin`, direktori aplikasi: `/home/admin/akmv2`).
  - Kiosk Autostart: `~/.config/labwc/autostart` menjalankan `/home/admin/akmv2/kiosk_autostart.sh` (Chromium fullscreen `http://127.0.0.1:5000`).
  - Penting: Jangan memutus koneksi `wlan0` saat mengakses Raspi melalui SSH.

## 2. Layanan Docker (`docker-compose.yml`)
1. **`akmv2_web`**: Flask-SocketIO (`0.0.0.0:5000`, `network_mode: host`, `privileged: true`, mount `.:/app` dan `/var/run/dbus`). Menjalankan `sensor_publisher.py`, `ble_scale_service.py`, dan `app.py` via `start.sh`.
   - Login Web Default & Pembagian Hak Akses:
     - `admin` / `admin123` (**Administrator**): Akses penuh (`Home`, `Input Pasien`, `Mengukur`, `Data Pengukuran`, `Tambah User`, `Pengaturan`, `Evaluasi AI`, `Shutdown`).
     - `operator` / `operator123` (**Operator**): Khusus pendaftaran data pasien (`Home` & `Input Pasien` saja — **tidak dapat melakukan pengukuran** `/measure` maupun mengakses `Data Pengukuran`).
   - **Format ID Pasien Standar (`MED-{id_pasien}`)**: Seluruh tampilan informasi pasien di pendaftaran (`register_patient.html`), sesi pengukuran (`measure.html`), daftar & biodata riwayat (`data_pengukuran.html`), ekspor CSV, serta hasil cetak (struk termal BLE/USB & cetak PDF browser) menggunakan kode **`MED-{id_pasien}`** (misal `MED-1`, `MED-4`).
2. **`akmv2_postgres`**: PostgreSQL 15 (`5433:5432`), DB: `health_monitoring_db`, User: `admin`, Password: `akmv2_udinus_password`.
3. **`akmv2_mqtt`**: Eclipse Mosquitto 2 (`1883:1883`).
4. **`akmv2_adminer`**: Adminer (`8080:8080`, Sistem: `PostgreSQL`, Server: `db`, Pengguna: `admin`, Sandi: `akmv2_udinus_password`, DB: `health_monitoring_db`).

## 3. Konfigurasi Sensor I2C (`/dev/i2c-1`) & Literatur Spektral
1. **`0x5A` — `MLX90614` (Suhu Tubuh Inframerah)**:
   - Durasi scan `5 detik` (`1 Hz`). Deteksi bus wajib menggunakan SMBus `read_word_data(0x5A, 0x07)` (bukan `read_byte`).
2. **`0x57` — `MAX30102` (Oximeter SpO2, BPM, Estimasi Tensi SYS/DIA)** & **Tensimeter BLE `Omron HEM-7156T`**:
   - **2 Metode Pembacaan Tekanan Darah (`templates/measure.html`)**:
     1. **Tensimeter Omron HEM-7156T (Bluetooth BLE)**:
        - Nama perangkat: `BLEsmart_0000057A005FBFE225DC`, MAC Default: `00:5F:BF:E2:25:DC` (Service `0x1810`, Characteristic `0x2A35` IEEE-11073 16-bit SFLOAT, Time Sync `0x2A2B`, RACP `0x2A52`).
        - Dikelola oleh `ble_scale_service.py` dengan *single-radio adapter lock* (`hci0`) via topik MQTT `medical/cmd/omron` -> `medical/omron`, serta dicatat ke `raw_sensor_data` dengan `sensor_type = 'tensi_omron_ble'`.
        - Hasil detak nadi (`Pulse / BPM`) dari Omron otomatis dimasukkan ke kartu **Detak Jantung (`bpm`)** sekaligus kartu **Tekanan Darah (`tensi`)**.
        - Fitur **Scan & Pair Omron (`-P-`)** tersedia di halaman **Pengaturan** (`/settings`) maupun langsung di modal **Pilih Metode Pengukuran Tekanan Darah** (`/measure`).
     2. **Sensor Optik `MAX30102` (`0x57`)**:
        - Durasi scan `6 detik` (ADC internal `100 Hz` dengan FIFO averaging `4` = output `25 Hz` ≈ `150 sampel` Red & IR).
        - `enable_leds()` selalu menulis ulang register `FIFO=0x50`, `SPO2=0x47`, `LED=0x37` untuk mencegah reset POR saat sensor cabut-pasang.
     3. **Pengukuran Pembanding Ganda (Omron vs Sensor MAX30102) untuk Kalibrasi & Fine-Tuning**:
        - Setelah mengukur dengan salah satu metode (Omron atau MAX30102), pengguna dapat mengukur lagi dengan metode lainnya pada sesi pasien yang sama melalui tombol `+ Bandingkan dgn Sensor MAX30102` / `+ Bandingkan dgn Tensimeter Omron` di kartu Tekanan Darah atau lewat menu Pilih Pengukuran.
        - Kedua data disimpan berdampingan di tabel `measurements` (`sensor_bp_sys/dia/pulse`, `omron_bp_sys/dia/pulse`, `bp_source`) dan otomatis ditautkan pada `raw_sensor_data` (`auto_link_ppg_omron_pair`).
        - Halaman **Evaluasi AI** (`/laporan_evaluasi`) dan **Pengaturan** (`/settings`) menyediakan fitur **Auto-Kalibrasi Offset (`SYS, DIA, BPM`) dari Data Omron** (`/api/ml_dataset/calibrate_ppg_from_omron`), **Fine-Tune Model ML Gelombang PPG vs Omron** (`/api/ml_dataset/train_ppg_model` -> `model/max30102_ppg_omron.joblib`), serta **Export CSV Pembanding MAX30102 vs Omron** (`/api/ml_dataset/export_ppg_omron_csv`).
3. **`0x49` — `AS7265x` Triad 18-Channel (`410–940 nm`, Gula Darah, Kolesterol, Asam Urat)**:
   - Sampling kontinu optimal **`~3.3 – 3.5 Hz`** (`INTEG = 49` ≈ `278 ms/frame`, `Gain = 64x`, arus 3 LED `25 mA`), durasi scan **`7 detik`** (`~20–25 frame` × 18 kanal).
   - Pra-pemrosesan: buang `2 frame` transien awal (*settling time*), saring *outlier* goyangan jari per kanal dengan metode **IQR (*Interquartile Range*)**, dan hitung normalisasi **L2**.
   - **Kanal Aktif Berbasis Literatur**:
     - **Gula Darah**: `D(485)`, `I(645)`, `V(810-isosbestik)`, `W(860)`, `K(900)`, `L(940)` (*Shokrekhodaei et al., 2021; Hina & Saadeh, 2022*).
     - **Kolesterol**: `R(610)`, `S(680)`, `V(810)`, `W(860)`, `L(940)` (*Arnita et al., 2026; Umar et al., 2020*).
     - **Asam Urat**: `A(410)`, `B(435)`, `U(760)`, `V(810)`, `K(900)`, `L(940)` (*Umar & Alyah, 2020; Sumarti et al., 2024; Lin et al., 2022*).

## 4. Ground-Truth & Pipeline Machine Learning (`raw_sensor_data`)
- Tabel `raw_sensor_data` menyimpan `raw_values` (18-kanal bersih IQR), `raw_frames` (matriks penuh `N×18` frame + gelombang PPG + Hz), `context_features` (`umur`, `jenis_kelamin`, `suhu`, `spo2`, `bpm`, `sys`, `dia`), serta `ground_truth_value` & `ground_truth_source`.
- Input *Ground-Truth* tersedia langsung di kartu hasil pengukuran (`templates/measure.html`) maupun di tabel halaman **Evaluasi AI** (`templates/evaluation.html`).
- Ekspor dataset siap latih tersedia di `/api/ml_dataset/export_csv` dan `/api/ml_dataset/export_json`. Pelatihan model otomatis (`RandomForest + Ridge` -> `model/as7265x_<target>.joblib`) tersedia melalui `/api/ml_dataset/train_model` minimal 8 sampel *Ground-Truth*.

- **UI Khusus, 4 Perangkat BLE (Printer MP58, Omron, Timbangan eufy T9120, Tinggi bleScaleHeight), Responsivitas Kiosk `1024x600`, & Aset Logo**:
  - **Timbangan Berat Badan BLE (`eufy T9120` / Eufy Smart Scale A1)**: MAC Default **`BC:0F:B7:1B:6E:B0`**, Service UUID `0xFFF0` (Notify `0xFFF4` `0000fff4-0000-1000-8000-00805f9b34fb`, Battery `0x2A19`), Manufacturer Data `<0x0FBC>` frame 11-byte diawali `0xCF` (`weight_kg = ((pkt[4] << 8) | pkt[3]) / 100.0`, `pkt[9] == 0x00` final terkunci, `pkt[9] == 0x01` live measuring, `pkt[10]` XOR checksum). Dikelola di `ble_scale_service.py` baik lewat notifikasi GATT `0xFFF4` maupun pasif *BLE Advertisement*, tercatat ke `raw_sensor_data` (`sensor_type = 'berat_eufy_ble'`), dan menghitung **IMT/BMI otomatis** di `templates/measure.html` saat tinggi & berat badan terisi.
  - **Alat Ukur Tinggi Badan Ultrasonik BLE (`firmware/esp32c3_height_ble/esp32c3_height_ble.ino`)**: MAC Default **`DC:B4:D9:8C:4C:1E`**, berbasis **ESP32-C3 Super Mini** + **`HC-SR04`** (`TRIG=GPIO4`, `ECHO=GPIO5` dgn pembagi tegangan `1kΩ+2kΩ` bila `VCC=5V`) + **OLED 0.91" `128x32` SSD1306** (`SDA=GPIO6`, `SCL=GPIO7`) + **3 Push Button** (`BTN1 UKUR/HOLD/+ = GPIO0`, `BTN2 SET OFFSET/RESET 0 = GPIO1`, `BTN3 RESET/LIVE/- = GPIO3`, `LED BLE = GPIO8`). Menggunakan mode pembacaan jarak ultrasonik langsung (`2.5 cm – 400.0 cm`), mengiklankan nama BLE **`bleScaleHeight`** (Service `4fafc201-1fb5-459e-8fcc-c5c9c331914b`, Char `beb5483e-36e1-4688-b7f5-ea07361b26a8` `NOTIFY, READ` UTF-8 cm) yang dibaca oleh `ble_scale_service.py` dan dicatat ke `raw_sensor_data` (`sensor_type = 'tinggi_esp32_ble'`).
  - **Panel Pengaturan Pairing & Cek Koneksi Antropometri BLE (`templates/settings.html`)**: Menyediakan 2 kartu khusus (**Timbangan Berat Badan BLE `eufy T9120`** & **Alat Ukur Tinggi Badan BLE `bleScaleHeight`**) dengan input **Simpan MAC** dan tombol **Scan & Cek Koneksi** (`medical/cmd/anthro_ble` -> `medical/anthro_ble`, SocketIO `anthro_ble_status`).
  - **Kalkulasi BMI (IMT) Berbasis Gender, Umur, Berat & Tinggi Badan (`calculate_bmi_info` di `app.py` & `measure.html`)**: Membedakan kurva anak/remaja (`<18 th` Laki-laki vs Perempuan), dewasa (`18–59 th` Laki-laki vs Perempuan Kemenkes RI), dan lansia (`>=60 th` Laki-laki vs Perempuan) beserta rentang berat ideal (`kg`). Ditampilkan di kotak **Detail Pasien (di bawah Email)** pada `templates/measure.html`, di banner & tabel `Detail Riwayat` pada `templates/data_pengukuran.html`, serta ikut tercetak beserta keterangannya pada seluruh fitur **Print** (baik dari menu `Mengukur` maupun `Data Pengukuran`).
  - **Header Logo UDINUS + MEDISYN Saat Print & Fitur Cetak Riwayat 1 Hari / Range (`app.py`, `data_pengukuran.html`, `evaluation.html`, `measure.html`)**: Struk termal ESC/POS 58mm merender bitmap monokrom `GS v 0` (`368x74` dot) gabungan `logo_udinus.png` + `logo_medisyn_penuh.png` di bagian atas struk, dan cetak laporan browser (`@media print`) menampilkan kop penuh **Logo UDINUS + Logo MEDISYN**. Halaman `Detail Riwayat` (`templates/data_pengukuran.html`) memiliki tabel *scrollable* rapi serta fitur **Print Data** untuk **1 hari tertentu**, **range waktu tertentu**, atau per baris kunjungan (`/api/print_patient_history` & cetak PDF browser).
  - **Responsivitas Layar Kiosk `1024x600` & Pagination Evaluasi AI (`static/style.css`, `templates/evaluation.html`)**: Sidebar menggunakan flex-column `100vh` (`position: sticky; top: 0` dengan `html, body { overflow-x: clip }`) sehingga logo UDINUS & tulisan `Created by FTC UDINUS` selalu terlihat utuh tanpa terpotong di `1024x600`, `#content` bebas geser kanan (`min-width: 0`, nol *horizontal overflow* di `/laporan_evaluasi`), dan setiap tabel data di halaman Evaluasi AI (`#tablePpgOmron` & `#tableGroundTruth`) memiliki **pagination 10 baris per halaman** dengan navigasi **`Prev 1 2 3 ... Next`** (jika lebih dari 3 halaman).
  - **POS Printer 58 MP58 (Bluetooth BLE & USB)**: Terhubung secara nirkabel via Bluetooth Low Energy ke **`RPP02N`** (MAC Default: `DC:0D:51:61:2D:52`, Service `0x18F0` -> Write Char `0x2AF1` / `e7810a71...` -> `bef8d6c9...` / `49535343...`), dengan `ControllerMode = le` (`btmgmt bredr off`) agar tidak terkena `br-connection-profile-unavailable`, serta fallback otomatis ke USB (`0x0416:0x5011`).
  - **Touch Virtual Keyboard**: `static/virtual-keyboard.js` menangani input layar sentuh `QDTECH MPI7002` secara native di web.
- **Alur Konfirmasi Pengukuran**: Kartu hasil menampilkan tombol `[Ulang]` dan `[Selesai]` -> memunculkan modal konfirmasi *"Apakah hasil pengukuran berikut sudah sesuai semua?"* -> mengunci parameter yang sudah sesuai dan mengubah tombol pilihannya menjadi **abu-abu (`grey`)**.
- **Penguncian Menu Navigasi Selama Sesi Pengukuran**: Saat sesi pengukuran pasien sedang berjalan di `templates/measure.html`, seluruh menu navigasi di *sidebar* otomatis dikunci (`.sidebar.session-locked` dengan ikon gembok & *toast* peringatan) agar operator tidak salah menekan menu lain di tengah sesi. Menu kembali terbuka otomatis setelah menekan **`Simpan & Selesai Sesi`** atau **`Ganti Pasien Lain`**.
- **Sidebar & Logo**: Saat sidebar di-*minimize*, hanya menampilkan ikon huruf **`M` MEDISYN** (`static/img/logo_medisyn_icon.png`). File master PNG resolusi tinggi `300 DPI` tersimpan di folder `logo/` (`logo_m.png`, `logo_medisyn_penuh.png`, `logo_udinus.png`).
- **Identitas Fakultas & Kampus**: **Fakultas Teknologi Cerdas (FTC) — Universitas Dian Nuswantoro (UDINUS)** (`Created by FTC UDINUS` pada footer sidebar `templates/base.html`).
- **Perangkat Keras Fisik Koper MEDISYN**: Koper *hardcase* portabel berisi layar sentuh 7", kompartemen penyimpanan depan, **Tombol Power Logam berindikator LED merah/oranye**, **3 Soket Konektor Ulir Logam (*Aviation Plug*)**, serta **3 Klip Penjepit Jari Sensor**: **`SENSOR 1`** (`AS7265x` — Gula Darah, Asam Urat, Kolesterol), **`SENSOR 2`** (`MAX30102` — Detak Jantung, Saturasi Oksigen, Tekanan Darah), dan **`SENSOR 3`** (`MLX90614` — Suhu Tubuh).
- **Paket Berkas Pengajuan Paten & HKI DJKI (`HKI/`)**: Berisi [`HKI/00_RINGKASAN_PATEN_MEDISYN.md`](HKI/00_RINGKASAN_PATEN_MEDISYN.md) (draf deskripsi paten + klaim + abstrak dengan nomor referensi `(100)–(575)`), 5 diagram paten standar monokrom DJKI (`HKI/01_DIAGRAM_PATEN/`: Diagram Blok Sistem, Arsitektur Program 5 Lapis, Flowchart Utama, Flowchart Spektroskopi 18-Kanal IQR/ML, Flowchart Orkestrasi 4 BLE Single-Radio Lock dalam `.svg`, `.png`, & `Kompilasi_Gambar_Paten_MEDISYN_DJKI.pdf`), 5 versi berwarna (`HKI/02_DIAGRAM_PRESENTASI_BERWARNA/`), serta 20 tangkapan layar antarmuka web (`HKI/03_SCREENSHOT_WEB/` & `Lampiran_Screenshot_Antarmuka_Web_MEDISYN.pdf`).
- **Buku Panduan Penggunaan (PDF Lengkap 14 Halaman A4)**: Panduan visual perangkat fisik koper, pemasangan konektor sensor, prosedur menyalakan & mematikan 2 tahap, serta *screenshot* seluruh menu aplikasi beserta kegunaan dan langkah penggunaannya (tanpa keterangan durasi baca) tersimpan di `panduan/Panduan_Penggunaan_MEDISYN.pdf`.
- Riwayat percakapan lengkap pembangunan sistem ini tersimpan di `HANDOFF_CHAT_HISTORY.md`.
