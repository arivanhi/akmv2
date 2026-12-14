# MEDISYN — Medical System Integration (FTC UDINUS)

Platform koper pemeriksaan kesehatan portabel terpadu dari **Fakultas Teknologi Cerdas (FTC) — Universitas Dian Nuswantoro (UDINUS)** yang menggabungkan antarmuka layar sentuh modern **AKM** (`Flask-SocketIO` + `PostgreSQL 15` + `Mosquitto MQTT` + `Adminer` + `API Puskesmas/Dinkes`) dengan **3 Klip Sensor Jari jalur I2C** (`SENSOR 1: AS7265x 18-Channel`, `SENSOR 2: MAX30102`, `SENSOR 3: MLX90614`) serta ekosistem perangkat nirkabel **Bluetooth Low Energy (BLE)** di atas **Docker**.

## Buku Panduan Penggunaan & Berkas HKI / Paten
- **Paket HKI & Paten DJKI Lengkap (`HKI/`)**: [`HKI/README.md`](HKI/README.md) & [`HKI/00_RINGKASAN_PATEN_MEDISYN.md`](HKI/00_RINGKASAN_PATEN_MEDISYN.md) — berisi draf deskripsi paten ber-nomor referensi `(100)–(575)`, 5 gambar paten standar monokrom DJKI ([`Kompilasi_Gambar_Paten_MEDISYN_DJKI.pdf`](HKI/01_DIAGRAM_PATEN/Kompilasi_Gambar_Paten_MEDISYN_DJKI.pdf), SVG, PNG), 5 diagram berwarna presentasi ([`HKI/02_DIAGRAM_PRESENTASI_BERWARNA/`](HKI/02_DIAGRAM_PRESENTASI_BERWARNA/)), serta 20 *screenshot* antarmuka web terbaru ([`Lampiran_Screenshot_Antarmuka_Web_MEDISYN.pdf`](HKI/03_SCREENSHOT_WEB/Lampiran_Screenshot_Antarmuka_Web_MEDISYN.pdf)).
- **PDF Panduan Lengkap Perangkat Fisik & Menu Aplikasi (14 Halaman A4)**: [`panduan/Panduan_Penggunaan_MEDISYN.pdf`](panduan/Panduan_Penggunaan_MEDISYN.pdf) — mencakup foto bagian koper, 3 klip sensor jari (`SENSOR 1/2/3`), pemasangan konektor ulir, cara menyalakan & mematikan daya 2 tahap, serta *screenshot* seluruh menu beserta kegunaan dan cara menggunakannya.
- **Naskah & Narasi Video Panduan MEDISYN (Siap Produksi & TTS)**: [`panduan/NARASI_VIDEO_PANDUAN_MEDISYN.md`](panduan/NARASI_VIDEO_PANDUAN_MEDISYN.md) — storyboard 10 segmen (Bab 1–11), arahan visual/B-Roll, teks layar, naskah *voice-over* murni siap *teleprompter*/TTS, serta opsi pemecahan episode Operator & Admin.
- **Konteks Proyek & Arsitektur Teknis**: [`.agents/rules/medisyn-project-context.md`](.agents/rules/medisyn-project-context.md)
- **Riwayat Pengembangan & Handoff Multi-PC**: [`HANDOFF_CHAT_HISTORY.md`](HANDOFF_CHAT_HISTORY.md)

## Fitur Utama
1. **Antarmuka Layar Sentuh Kiosk Responsif (`1024x600`) & Kode Pasien `MED-{id_pasien}`**:
   - Login multi-role (**`admin`**: akses penuh pengukuran, riwayat, pengaturan, evaluasi AI, & shutdown; **`operator`**: khusus mengisi pendaftaran pasien baru / *Input Pasien* tanpa akses mengukur), *Touch Virtual Keyboard* otomatis (QWERTY & Numpad), *sidebar sticky* dengan footer **`Created by FTC UDINUS`** yang utuh pada layar `1024x600`, *minimize* sidebar dengan ikon **`M`**, serta penguncian menu navigasi otomatis selama sesi pengukuran berjalan (`.sidebar.session-locked`).
   - Registrasi pasien dengan kode identitas **`MED-{id_pasien}`** (tampil di pendaftaran, *Detail Pasien* sesi pengukuran, *Data Pengukuran*, ekspor CSV, dan seluruh hasil cetak), *autocomplete* Provinsi/Kecamatan/Kelurahan, kalkulasi **BMI (IMT) & keterangan otomatis berdasarkan jenis kelamin, umur, berat, dan tinggi badan** (tampil di *Detail Pasien* di bawah *Email* serta tercetak lengkap pada struk/laporan), alur konfirmasi kartu hasil (`Ulang` / `Selesai` dengan penanda tombol *grey*), tabel riwayat *scrollable* & fitur **Print 1 Hari / Range Waktu**, grafik tren `Chart.js`, pengiriman email, dan sinkronisasi API Puskesmas/Dinkes.
2. **9 Parameter Pemeriksaan Terintegrasi**:
   - **Spektroskopi Optik 18-Kanal (`AS7265x`, I2C `0x49`, `@ ~3.4 Hz` + Filter IQR + L2 Norm)**: Gula Darah, Kolesterol Total, dan Asam Urat (mendukung ukur tunggal maupun **Paket Cepat Spektro 3-in-1**).
   - **Tekanan Darah (`SYS/DIA` & `Pulse`) — 2 Metode & Mode Pembanding**:
     1. **Tensimeter BLE Omron HEM-7156T (`00:5F:BF:E2:25:DC` / `BLEsmart`, Service `0x1810` / Char `0x2A35`)**: Akuisisi otomatis dari manset lengan disertai pengisian otomatis kartu Detak Jantung (`BPM`) dan fitur **Scan & Pairing (`-P-`)** langsung dari web.
     2. **Sensor Optik PPG (`MAX30102`, I2C `0x57`)**: Estimasi non-manset berbasis *Pulse Wave Analysis*, lengkap dengan fitur **Pembanding Ganda (Omron vs Sensor)** dalam satu sesi.
   - **Oximeter (`MAX30102`, I2C `0x57`)**: SpO2 (`%`) & Detak Jantung (`BPM`) (ukur tunggal maupun **Paket Cepat Oximeter 3-in-1**).
   - **Termometer Inframerah (`MLX90614`, I2C `0x5A`)**: Suhu Tubuh (`°C`).
   - **Antropometri BLE / Manual (+ Hitung IMT Otomatis & Cek Koneksi di Pengaturan)**:
     - **Tinggi Badan (`cm`)**: Terhubung nirkabel ke stadiometer ultrasonik **`bleScaleHeight`** (MAC default `DC:B4:D9:8C:4C:1E`, Service `4fafc201-1fb5-459e-8fcc-c5c9c331914b`, Char `beb5483e-36e1-4688-b7f5-ea07361b26a8`, `ESP32-C3 Super Mini + HC-SR04 + OLED 0.91" + 3 Push Button`, firmware di [`firmware/esp32c3_height_ble/`](firmware/esp32c3_height_ble/)) atau input manual.
     - **Berat Badan (`kg`)**: Terhubung nirkabel ke timbangan digital **`eufy T9120`** (*Eufy Smart Scale A1*, MAC default `BC:0F:B7:1B:6E:B0`, Service `0xFFF0` / Notify `0xFFF4` & frame BLE `0xCF`) atau input manual, lengkap dengan fitur **Simpan MAC** dan **Scan & Cek Koneksi** di menu **Pengaturan**.
3. **Cetak Struk Nirkabel POS Printer 58 MP58 (`RPP02N` BLE & USB) & Laporan Berlogo UDINUS + MEDISYN**:
   - Pencetakan struk termal ESC/POS langsung via Bluetooth Low Energy ke **`RPP02N`** (MAC default `DC:0D:51:61:2D:52`, dengan fallback USB `0x0416:0x5011`) lengkap dengan **bitmap Logo UDINUS & Logo MEDISYN**, hasil pemeriksaan, serta **nilai & keterangan BMI**—baik dari menu **Mengukur** maupun cetak **1 hari / range waktu** dari menu **Data Pengukuran**.
4. **Kalibrasi Offset, Ground-Truth, & Pipeline Machine Learning (Tabel Pagination 10 Data/Halaman)**:
   - Penyimpanan matriks sampel mentah (`raw_sensor_data`), input nilai pembanding standar (*Ground-Truth*), **Auto-Kalibrasi Tensi & BPM dari Data Omron**, ekspor dataset CSV/JSON, pelatihan ulang model ML (`RandomForest + Ridge`), serta tabel data responsif bebas geser kanan dengan **pagination 10 data per halaman (`Prev 1 2 3 ... Next`)** di menu **Evaluasi AI**.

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
