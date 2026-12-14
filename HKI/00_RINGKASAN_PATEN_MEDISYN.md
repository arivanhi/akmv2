# DRAF TEKNIS DESKRIPSI PATEN — MEDISYN

> **Catatan Pengajuan:** Dokumen ini disusun mengikuti struktur baku **Deskripsi Paten / Paten Sederhana DJKI Kementerian Hukum dan HAM RI**, dengan pemetaan 1-ke-1 terhadap nomor referensi `(100)` sampai `(575)` pada berkas gambar di [`01_DIAGRAM_PATEN/`](01_DIAGRAM_PATEN/).

---

## JUDUL INVENSI

**SISTEM KOPER MONITORING KESEHATAN PORTABEL TERPADU BERBASIS MULTI-SENSOR OPTIK I2C, ORKESTRASI MULTI-PERANGKAT BLUETOOTH LOW ENERGY KUNCI RADIO TUNGGAL, DAN PEMBELAJARAN MESIN ADAPTIF BERBASIS GROUND-TRUTH**

---

## BIDANG TEKNIK INVENSI

Invensi ini berhubungan dengan bidang rekayasa sistem elektromedis portabel, perangkat lunak tertanam (*embedded software*), dan sistem informasi kesehatan berbasis *Internet of Medical Things* (IoMT). Secara khusus, invensi ini berkaitan dengan suatu sistem koper pemeriksaan kesehatan portabel terintegrasi (*MEDISYN — Medical System Integration*) yang mengombinasikan tiga modul sensor penjepit jari berbasis bus I2C, empat perangkat medis nirkabel *Bluetooth Low Energy* (BLE) pada satu adapter radio tunggal, arsitektur perangkat lunak kontainer *Docker* dengan pemisahan hak akses (*Role-Based Access Control*), serta metode akuisisi spektroskopi 18-kanal dengan penyaringan *Interquartile Range* (IQR) dan pelatihan ulang model pembelajaran mesin (*Machine Learning*) secara mandiri di dalam perangkat.

---

## LATAR BELAKANG INVENSI

Pelayanan pemeriksaan kesehatan primer di lapangan seperti Posbindu, Posyandu, dan Puskesmas keliling umumnya masih mengandalkan berbagai alat ukur terpisah (alat cek darah invasif berbasis strip sekali pakai, termometer, oksimeter, tensimeter manset, timbangan, dan meteran tinggi badan) yang pencatatannya dilakukan secara manual. Kondisi tersebut menimbulkan sejumlah permasalahan teknis:

1. **Fragmentasi Perangkat dan Pencatatan Manual:** Data dari masing-masing alat medis harus disalin secara manual sehingga rentan terhadap kesalahan pencatatan identitas pasien maupun kesalahan transkripsi angka klinis.
2. **Ketergantungan pada Strip Invasif Sekali Pakai dan Sensitivitas Artefak Gerak:** Skrining gula darah, kolesterol, dan asam urat menggunakan sampel darah kapiler menimbulkan biaya habis pakai tinggi serta ketidaknyamanan pasien; sementara pembacaan sensor optik non-invasif kerap terganggu oleh ketidakstabilan awal LED (*thermal settling*) dan artefak goyangan jari.
3. **Konflik Akses Bus I2C dan Radio Bluetooth Tunggal:** Pada komputer papan tunggal (*Single-Board Computer*) portabel, pengaksesan simultan beberapa sensor I2C maupun beberapa perangkat BLE (tensimeter, timbangan, stadiometer, dan printer struk) kerap memicu kegagalan koneksi, tabrakan pemindaian radio (*radio contention*), hingga galat profil klasik BR/EDR pada printer termal BLE.
4. **Keterbatasan Kalibrasi Lokal dan Risiko Pengoperasian Lapangan:** Model estimasi optik tanpa fasilitas perekaman data mentah (*raw time-series*) dan pelabelan pembanding (*Ground-Truth*) sulit ditingkatkan akurasinya di lapangan; di sisi lain, tidak adanya pemisahan peran pendaftar vs pemeriksa serta penguncian sesi ukur dapat menyebabkan tabrakan operasional maupun kerusakan basis data saat perangkat dimatikan secara mendadak.

Oleh karena itu, diperlukan suatu sistem monitoring kesehatan portabel terpadu yang menyelesaikan seluruh kendala perangkat keras, komunikasi, pemrosesan sinyal, hingga manajemen data klinis secara menyeluruh dalam satu unit koper.

---

## RINGKASAN INVENSI

Invensi ini menyediakan sistem monitoring kesehatan portabel terpadu **MEDISYN (100)** yang diintegrasikan ke dalam satu koper pelindung (*hardcase*) lengkap dengan layar sentuh *Kiosk* 7 inci **(121)**, tiga klip penjepit jari sensor I2C berkonektor ulir logam **(110)**, komputer pemroses utama berbasis Raspberry Pi 5 berkontainer *Docker* **(140)**, serta orkestrasi empat perangkat medis nirkabel BLE **(150)**.

Aspek kebaruan teknis utama dari invensi ini meliputi:

1. **Integrasi Arsitektur Hibrida I2C + 4 Perangkat BLE Berarbitrase Kunci Tunggal:** Penggabungan kunci *thread-safe* `I2C_LOCK` untuk 3 sensor jari (`AS7265x`, `MAX30102`, `MLX90614`) dan kunci radio tunggal `ble_adapter_lock` dalam mode *LE Only* (`hci0`) untuk mengorkestrasi 4 perangkat BLE secara berurutan tanpa konflik (`Omron HEM-7156T`, `eufy T9120`, `bleScaleHeight`, dan `POS Printer 58 MP58`).
2. **Metode Pemrosesan Spektroskopi 18-Kanal Kontinu dengan Eliminasi Transien, Filter IQR, & Retraining ML Lokal:** Akuisisi kontinu `~3.4 Hz` (`INTEG=49`, `Gain=64x`), eliminasi 2 *frame* transien awal, penyaringan *outlier* *Interquartile Range* (IQR) per kanal, normalisasi vektor L2, seleksi kanal panjang gelombang spesifik berbasis literatur untuk glukosa, kolesterol, dan asam urat, penyimpanan matriks penuh `N×18` *frame* ke PostgreSQL JSONB, serta pelatihan ulang model ensemble (`RandomForest + Ridge`) secara lokal setelah terkumpul minimal 8 label *Ground-Truth*.
3. **Mekanisme Pengukuran Pembanding Ganda Tekanan Darah (Omron BLE vs PPG MAX30102):** Penautan otomatis (*auto-link*) data gelombang nadi PPG optik dengan pembacaan klinis manset `Omron HEM-7156T` (`0x2A35` IEEE-11073 SFLOAT) pada sesi pasien yang sama untuk menjalankan auto-kalibrasi *offset* (`SYS, DIA, BPM`) dan *fine-tuning* model ML PPG.
4. **Kalkulator BMI Klinis Sensitif Gender & Umur Terintegrasi Cetak Dual-Logo ESC/POS:** Perhitungan BMI yang membedakan kurva anak/remaja (`<18` tahun), dewasa (`18–59` tahun), dan lansia (`≥60` tahun) untuk laki-laki vs perempuan beserta rentang berat badan ideal, ditampilkan langsung pada panel detail pasien dan dicetak otomatis bersama kode identitas standar **`MED-{id_pasien}`** serta komposit *bitmap* dual-logo (`GS v 0`, `368×74` dot) pada printer termal 58 mm.
5. **Pengendalian Operasional Lapangan Berbasis Peran (RBAC) & Kunci Sesi Navigasi:** Pembatasan ketat peran **Operator** khusus untuk pengisian pendaftaran pasien (`Input Pasien` dengan penerbitan kode `MED-{id_pasien}`), peran **Admin** untuk pengukuran dan evaluasi, penguncian navigasi *sidebar* otomatis selama sesi berlangsung, konfirmasi parameter dua tahap (`Ulang`/`Selesai` menjadi tombol abu-abu), serta prosedur *Safe Shutdown* dua tahap untuk melindungi basis data PostgreSQL.

---

## URAIAN SINGKAT GAMBAR

- **Gambar 1** (`01_DIAGRAM_PATEN/Gambar_1_Diagram_Blok_Sistem_MEDISYN.png`) memperlihatkan diagram blok sistem menyeluruh dari perangkat keras koper portabel, subsistem 3 klip sensor jari I2C, unit pemroses utama Raspberry Pi 5 berbasis *Docker*, ekosistem 4 perangkat nirkabel BLE, dan integrasi jaringan/API.
- **Gambar 2** (`01_DIAGRAM_PATEN/Gambar_2_Arsitektur_Program_Perangkat_Lunak.png`) memperlihatkan arsitektur program perangkat lunak berlapis lima (*5-tier software architecture*) mulai dari lapisan antarmuka *Kiosk* hingga persistensi basis data dan firmware mikrokontroler.
- **Gambar 3** (`01_DIAGRAM_PATEN/Gambar_3_Flowchart_Sistem_Utama_EndToEnd.png`) memperlihatkan diagram alir (*flowchart*) operasional utama sistem mencakup pemisahan peran *Operator* dan *Admin*, penerbitan kode `MED-{id_pasien}`, penguncian sesi, kalkulasi BMI otomatis, serta luaran cetak dan sinkronisasi API.
- **Gambar 4** (`01_DIAGRAM_PATEN/Gambar_4_Flowchart_Akuisisi_Spektroskopi_IQR_ML.png`) memperlihatkan diagram alir khusus algoritma akuisisi spektroskopi 18-kanal `AS7265x`, eliminasi *frame* transien, penyaringan *outlier* IQR, seleksi kanal literatur, dan siklus pelatihan ulang *Machine Learning* berbasis *Ground-Truth*.
- **Gambar 5** (`01_DIAGRAM_PATEN/Gambar_5_Flowchart_Akuisisi_BLE_MultiPerangkat_SingleRadio.png`) memperlihatkan diagram alir orkestrasi empat perangkat nirkabel BLE menggunakan mekanisme kunci radio tunggal (`ble_adapter_lock`) dalam mode *LE Only*.

---

## URAIAN LENGKAP INVENSI

### 1. Susunan Perangkat Keras & Blok Sistem (Mengacu pada Gambar 1)

Mengacu pada **Gambar 1**, sistem koper monitoring kesehatan portabel **MEDISYN (100)** tersusun atas enam subsistem utama:

1. **Subsistem Sensor Klip Jari I2C (110):** Terhubung melalui tiga konektor logam berulir (*Aviation Plug*) pada bodi koper ke jalur bus `/dev/i2c-1`, terdiri dari:
   - **Klip Sensor 1 (111):** Modul spektrometer triad 18-kanal `AS7265x` (alamat I2C `0x49`, rentang spektral `410 nm – 940 nm`) untuk estimasi non-invasif Gula Darah, Kolesterol Total, dan Asam Urat.
   - **Klip Sensor 2 (112):** Modul fotopletismografi PPG `MAX30102` (alamat I2C `0x57`, panjang gelombang Merah `660 nm` dan Inframerah `880 nm`, output `25 Hz` dengan *FIFO averaging* `4`) untuk pengukuran SpO2, Detak Jantung (BPM), dan estimasi tekanan darah non-manset berbasis *Pulse Wave Analysis* (PWA).
   - **Klip Sensor 3 (113):** Modul termometer inframerah non-kontak `MLX90614` (alamat I2C `0x5A`, pembacaan register `0x07` objek dan `0x06` ambien via `SMBus`) untuk pengukuran Suhu Tubuh.
2. **Antarmuka Lokal & Klien Jaringan (120):** Mencakup layar sentuh *Kiosk* 7 inci resolusi `1024×600` **(121)** (`QDTECH MPI7002`) yang menjalankan peramban *Chromium Kiosk* lengkap dengan papan ketik sentuh virtual otomatis (*QWERTY* dan *Numpad*), serta akses klien web lokal melalui jaringan LAN/WiFi pada port `5000` **(122)** untuk pembagian kerja petugas meja pendaftaran (*Operator*) dan meja pemeriksaan (*Admin*).
3. **Subsistem Daya & Saklar Power Fisik LED (130):** Mengatur suplai catu daya 5V internal koper melalui tombol *Power* logam berindikator LED merah/oranye yang dipasangkan dengan prosedur *Safe Shutdown* 2 tahap (mematikan sistem operasi melalui menu perangkat lunak hingga layar padam, kemudian memutus saklar fisik) guna menjamin integritas basis data.
4. **Unit Pemroses Utama Raspberry Pi 5 Berbasis Docker (140):** Menjalankan layanan terisolasi yang meliputi:
   - Lapisan bus perangkat keras dan arbitrase kunci **(141)** berupa *mutex* `I2C_LOCK` dan kunci radio tunggal `ble_adapter_lock` pada adapter `hci0` mode *LE Only*.
   - Daemon akuisisi latar belakang **(142)** yaitu `sensor_publisher.py` (I2C) dan `ble_scale_service.py` (BLE *Bleak*).
   - *Message broker* internal `Eclipse Mosquitto MQTT` pada port `1883` **(143)** yang memisahkan proses akuisisi perangkat keras dari antarmuka web.
   - Server web dan mesin inferensi `app.py` (`Flask-SocketIO` pada port `5000`) **(144)** yang menangani autentikasi `bcrypt`, pembatasan peran RBAC, penerbitan kode pasien `MED-{id_pasien}`, inferensi/pelatihan ulang ML, auto-kalibrasi PPG-Omron, kalkulasi BMI, dan perenderan struk ESC/POS dual-logo.
   - Basis data relasional `PostgreSQL 15` pada port `5433` **(145)** beserta penyimpanan konfigurasi `calibration_config.json`, model ML `*.joblib`, dan antarmuka inspeksi `Adminer` pada port `8080` **(146)**.
5. **Ekosistem 4 Perangkat Nirkabel BLE (150):** Meliputi Tensimeter Manset `Omron HEM-7156T` **(151)** (`Service 0x1810`, `Char 0x2A35`), Timbangan Digital `eufy T9120` **(152)** (`Service 0xFFF0`/`0xFFF4` & *Advertisement* `<0x0FBC>` frame 11-byte `0xCF`), Stadiometer Ultrasonik `bleScaleHeight` berbasis `ESP32-C3 + HC-SR04 + OLED 0.91"` **(153)** (`Service 4fafc201...`, mode jarak langsung `2.5–400.0 cm`), dan Printer Struk Termal `POS 58 MP58 (RPP02N)` **(154)** (`Service 0x18F0`/`0x2AF1` dengan *fallback* otomatis ke USB `0x0416:0x5011`).
6. **Jaringan & Integrasi Layanan Kesehatan (160):** Modul pengelolaan WiFi `nmcli` **(161)** dan konektor sinkronisasi REST JSON ke server API Puskesmas / Dinas Kesehatan serta ekspor CSV/PDF **(162)**.

---

### 2. Arsitektur Program Perangkat Lunak Berlapis (Mengacu pada Gambar 2)

Mengacu pada **Gambar 2**, perangkat lunak MEDISYN dirancang dalam lima lapisan terpisah (*decoupled*) agar kegagalan pada satu sensor atau perangkat BLE tidak mengganggu ketersediaan server web maupun basis data:

- **Lapisan 1 — Presentasi & Kiosk Responsif (210):** Terdiri atas modul templat Jinja2 dan tata letak CSS responsif `1024×600` **(211)** (mempertahankan *sidebar sticky*, footer identitas institusi, mode *minimize* ikon `M`, dan kop cetak `@media print`), modul interaksi layar sentuh `virtual-keyboard.js` & penguncian navigasi `.session-locked` **(212)**, serta modul klien `Socket.IO`, grafik tren `Chart.js`, tabel riwayat *scrollable*, dan *pagination* Evaluasi AI 10 baris/halaman (`Prev 1 2 3 ... Next`) **(213)**.
- **Lapisan 2 — Logika Aplikasi & Mesin Klinis (220):** Menjalankan kontrol akses RBAC (`Operator` dibatasi khusus pendaftaran pasien, `Admin` penuh) & pemformat kode **`MED-{id_pasien}`** **(221)**; mesin klasifikasi klinis 9 parameter & fungsi kalkulasi BMI sensitif gender dan umur `calculate_bmi_info()` **(222)**; mesin cetak ESC/POS ber-logo raster `Pillow` `GS v 0` (`368×74` dot) serta cetak riwayat 1 hari/range **(223)**; dan manajemen konfigurasi kalibrasi, WiFi `nmcli`, API Puskesmas, serta *Safe Shutdown* **(224)**.
- **Lapisan 3 — Bus Pesan Asinkron MQTT (230):** Memisahkan kanal topik perintah **(231)** (`medical/cmd/*`, `medical/command`) dari kanal telemetri dan hasil pengukuran **(232)** (`medical/*`) yang diteruskan ke klien web melalui jembatan *WebSocket* `Socket.IO`.
- **Lapisan 4 — Layanan Akuisisi & Mesin AI/ML (240):** Terdiri dari *worker* sensor I2C `sensor_publisher.py` bermutex `I2C_LOCK` dengan deteksi *fail-fast* **(241)**; pustaka pemrosesan sinyal optik & *Machine Learning* `driver_as7265x_spektro.py` & `driver_max30102.py` **(242)**; serta *worker* BLE `ble_scale_service.py` berkunci tunggal `ble_adapter_lock` **(243)**.
- **Lapisan 5 — Persistensi, Firmware, & Layanan Eksternal (250):** Kontainer `PostgreSQL 15` **(251)** menyimpan skema `users`, `patients`, `measurements`, `raw_sensor_data` (`JSONB`), `puskesmas`, dan `master_wilayah`; berkas konfigurasi `calibration_config.json`, model `*.joblib`, dan `Adminer` **(252)**; serta firmware mikrokontroler `esp32c3_height_ble.ino` (penyimpanan *offset* NVS Flash & 3 tombol fisik) dan server API eksternal **(253)**.

---

### 3. Alur Operasional Utama Sistem (Mengacu pada Gambar 3)

Mengacu pada **Gambar 3**, proses operasional dimulai dari **(300)** menuju inisialisasi perangkat keras dan layanan *Docker* **(305)** hingga tampil halaman login **(310)**. Pada percabangan peran **(315)**:

- Apabila pengguna masuk sebagai **Operator** (cabang `Tidak`), sistem menempatkan pengguna pada mode terbatas **(320)** yang hanya menampilkan menu `Home` dan `Input Pasien` serta memblokir akses URL maupun *WebSocket* ke `/measure` dan `/data_pengukuran`. Operator mengisi biodata pasien dengan *autocomplete* wilayah **(322)** dan menyimpannya ke tabel `patients` sehingga sistem menerbitkan kode identitas standar **`MED-{id_pasien}`** yang langsung tampil pada daftar pasien terbaru **(324)**.
- Apabila pengguna masuk sebagai **Admin** (cabang `Ya`), petugas memilih pasien terdaftar berdasarkan `MED-{id_pasien}`/Nama/NIK atau mendaftarkan pasien baru **(330)**, kemudian sistem membuka sesi pengukuran dan mengaktifkan penguncian navigasi *sidebar* **(335)**. Petugas memilih parameter pemeriksaan **(340)** dan menjalankan akuisisi I2C/BLE via MQTT **(345)**.
- Pada percabangan **(350)**, apabila tinggi dan berat badan telah terukur, sistem otomatis menghitung **BMI (IMT) beserta keterangan klinis** berdasarkan jenis kelamin, umur, tinggi, dan berat badan **(352)** serta menampilkannya pada kotak *Detail Pasien* di bawah *Email*.
- Setiap hasil diverifikasi melalui percabangan konfirmasi **(355)**: pilihan `Ulang` mengulang akuisisi **(345)**, sedangkan pilihan `Ya` mengunci parameter dan mengubah warna tombol menjadi abu-abu **(360)**. Apabila sesi diakhiri pada percabangan **(362)**, seluruh rekam medis dan matriks data mentah ML disimpan ke basis data, pasangan Omron–PPG ditautkan otomatis, dan kunci *sidebar* dibuka **(365)**.
- Pasca-sesi **(370)**, petugas dapat mencetak struk ESC/POS (berlogo UDINUS + MEDISYN, kode `MED-{id_pasien}`, hasil ukur, dan keterangan BMI lengkap), mencetak riwayat 1 hari atau rentang tanggal dari menu *Data Pengukuran*, mengunggah data ke API Puskesmas, mengekspor CSV, maupun melatih ulang model di menu *Evaluasi AI*. Di akhir tugas, sistem dimatikan melalui *Safe Shutdown* 2 tahap **(380)** hingga selesai **(385)**.

---

### 4. Algoritma Spektroskopi 18-Kanal AS7265x, Penyaringan IQR, & Retraining ML (Mengacu pada Gambar 4)

Mengacu pada **Gambar 4**, ketika perintah `medical/cmd/spektro` diterima **(400)**, *worker* mengunci `I2C_LOCK` dan memeriksa kehadiran `AS7265x` (`0x49`) **(405)–(410)** dengan mekanisme *fail-fast* tanpa angka buatan **(412)** bila konektor lepas. Sensor dikonfigurasi pada `INTEG = 49` (`~278 ms/frame ≈ 3.4 Hz`), `Gain = 64x`, dan arus 3 LED `25 mA` **(415)** lalu merekam secara kontinu selama 7 detik (`~20–25 frame × 18 kanal`) **(420)**.

Setelah validasi keberadaan jari dan minimal 6 *frame* **(425)–(427)**, sistem mengeksekusi dua tahap pra-pemrosesan:
1. **Eliminasi 2 *frame* transien awal (430)** untuk membuang ketidakstabilan termal dan pencahayaan awal LED.
2. **Penyaringan *outlier* *Interquartile Range* (IQR) per kanal (435)** yang menghitung `Q1`, `Q3`, dan `IQR = Q3 − Q1`, hanya mempertahankan sampel pada rentang `[Q1 − 1.5·IQR, Q3 + 1.5·IQR]` guna menghilangkan lonjakan akibat goyangan jari, lalu menghitung vektor rata-rata bersih 18-kanal beserta normalisasi L2.

Fitur diekstraksi pada kanal berbasis literatur: Gula Darah `(485, 645, 810, 860, 900, 940 nm)` **(441)**, Kolesterol `(610, 680, 810, 860, 940 nm)` **(442)**, dan Asam Urat `(410, 435, 760, 810, 900, 940 nm)` **(443)**. Pada percabangan **(445)**, sistem memprioritaskan inferensi model ML terlatih (`RandomForest + Ridge`) **(447)** atau model *baseline* **(448)** ditambah koreksi kalibrasi `gain/bias`, kemudian menyimpan vektor bersih `raw_values` dan matriks penuh `N×18` `raw_frames` ke `raw_sensor_data` **(450)**. Melalui menu *Evaluasi AI*, pelabelan *Ground-Truth* alat strip/lab minimal 8 sampel memicu pelatihan ulang otomatis **(455)** yang menghasilkan model `*.joblib` baru untuk dipakai langsung pada pengukuran berikutnya **(465)**.

---

### 5. Orkestrasi 4 Perangkat BLE dengan Kunci Radio Tunggal (Mengacu pada Gambar 5)

Mengacu pada **Gambar 5**, setiap operasi BLE **(500)** memastikan adapter `hci0` berada pada mode *LE Only* (`btmgmt bredr off`) untuk mencegah konflik profil BR/EDR dan mengakuisisi kunci tunggal `ble_adapter_lock` **(505)**. Router **(510)** mengarahkan komunikasi ke salah satu dari empat jalur:

- **Jalur Tensimeter `Omron HEM-7156T` (520)–(525):** Mendukung *pairing* mode `-P-`, sinkronisasi waktu (`0x2A2B`), dekode IEEE-11073 16-bit SFLOAT (`0x2A35`) menjadi `SYS/DIA/Pulse`, pengisian otomatis kartu Tensi dan Detak Jantung, serta penautan pasangan pembanding terhadap `MAX30102` untuk auto-kalibrasi *offset* dan *fine-tuning* ML PPG.
- **Jalur Timbangan `eufy T9120` (530)–(535):** Mendukung pembacaan pasif *Manufacturer Data* `<0x0FBC>` dan notifikasi GATT `0xFFF4`, mendekode frame 11-byte `0xCF` (`uint16 LE / 100 kg`), memverifikasi *checksum* XOR, dan mengunci berat stabil (`pkt[9] == 0x00` atau 8 sampel berturut-turut dengan variasi `≤ 0.05 kg`).
- **Jalur Stadiometer `bleScaleHeight` (540)–(545):** Terhubung ke unit `ESP32-C3 + HC-SR04` pada mode jarak langsung `2.5–400.0 cm`, menerima notifikasi UTF-8 saat tombol `UKUR/HOLD` ditekan dengan *fallback* `READ` serta pembersihan karakteristik `"0.0"` saat tombol `RESET` ditekan.
- **Jalur Printer `POS 58 MP58 (RPP02N)` (550)–(555):** Mengonversi komposit logo UDINUS + MEDISYN menjadi bitmap monokrom `GS v 0` (`368×74` dot), menyusun struk berformat `MED-{id_pasien}` dan keterangan BMI terbungkus 32 karakter/baris, mengirimkannya per potongan 100 byte via GATT `0x18F0/0x2AF1`, serta beralih otomatis ke USB (`0x0416:0x5011`) bila BLE tidak tersedia.

Setelah setiap operasi, sistem menjalankan `bluetoothctl trust`, menyimpan MAC aktif ke `calibration_config.json`, dan melepas `ble_adapter_lock` **(560)**, mencatat log mentah ke `raw_sensor_data` dan memublikasikan hasil ke UI **(565)**, dengan dukungan verifikasi koneksi aktif di menu *Pengaturan* **(570)–(575)**.

---

## DRAF KLAIM PATEN (USULAN AWAL UNTUK KONSULTAN / SENTRA HKI)

1. **Klaim Mandiri 1 (Sistem Perangkat Keras & Perangkat Lunak Terpadu):**  
   Suatu sistem monitoring kesehatan portabel terpadu **(100)** berbentuk koper pelindung dengan layar sentuh terintegrasi **(121)** dan unit pemroses utama berbasis komputer papan tunggal berkontainer **(140)**, **dicirikan dengan** kombinasi:
   - subsistem tiga klip penjepit jari sensor berbasis bus I2C **(110)** berkonektor ulir logam yang diakses secara bergantian menggunakan kunci *mutex* `I2C_LOCK` **(141)**, meliputi spektrometer 18-kanal `AS7265x` **(111)**, sensor PPG `MAX30102` **(112)**, dan termometer inframerah `MLX90614` **(113)**;
   - ekosistem empat perangkat nirkabel *Bluetooth Low Energy* **(150)** meliputi tensimeter manset **(151)**, timbangan digital **(152)**, stadiometer ultrasonik **(153)**, dan printer struk termal **(154)** yang diorkestrasi pada satu adapter radio tunggal `hci0` mode *LE Only* menggunakan kunci arbitrase tunggal `ble_adapter_lock` **(141)**;
   - arsitektur perangkat lunak lima lapis **(210)–(250)** yang memisahkan proses akuisisi sensor dari server web melalui *message broker* MQTT **(143)/(230)** serta menyimpan rekam medis dan matriks data mentah sensor (`JSONB`) pada basis data lokal **(145)/(251)**.

2. **Klaim Mandiri 2 (Metode Akuisisi Spektroskopi Adaptif & Kalibrasi Lokal):**  
   Suatu metode estimasi non-invasif biomarker darah pada sistem sesuai Klaim 1, **dicirikan dengan** langkah-langkah:
   - mengakuisisi spektrum 18-kanal (`410–940 nm`) secara kontinu pada laju `~3.4 Hz` selama 7 detik **(415)–(420)**;
   - membuang 2 *frame* transien awal untuk meniadakan ketidakstabilan termal LED **(430)**;
   - menyaring *outlier* artefak gerak jari pada setiap kanal menggunakan rentang *Interquartile Range* `[Q1 − 1.5·IQR, Q3 + 1.5·IQR]` dan menormalisasi vektor 18-kanal dengan norma L2 **(435)**;
   - mengekstraksi himpunan kanal panjang gelombang spesifik untuk glukosa **(441)**, kolesterol **(442)**, dan asam urat **(443)**; serta
   - menyimpan matriks penuh `N×18` *frame* ke basis data **(450)** guna memfasilitasi pelabelan *Ground-Truth* dan pelatihan ulang model ensemble pembelajaran mesin (`RandomForest + Ridge`) secara lokal pada perangkat **(455)**.

3. **Klaim Turunan 3:** Sistem sesuai Klaim 1, di mana pengukuran tekanan darah mendukung mode pembanding ganda yang menautkan otomatis gelombang PPG dari klip sensor `MAX30102` **(112)** dengan pembacaan manset BLE `Omron HEM-7156T` **(151)** pada sesi pasien yang sama **(525)** untuk menghitung koreksi *offset* otomatis dan melatih ulang model ML PPG.

4. **Klaim Turunan 4:** Sistem sesuai Klaim 1, di mana unit pemroses utama **(144)** menerapkan pembatasan peran berbasis akses **(221)/(315)** yang membatasi akun *Operator* khusus pada pengisian pendaftaran pasien dengan penerbitan kode identitas terstandarisasi `MED-{id_pasien}` **(320)–(324)**, sementara akun *Admin* menjalankan pengukuran dengan penguncian navigasi *sidebar* otomatis selama sesi aktif **(335)** dan konfirmasi parameter dua tahap **(355)–(360)**.

5. **Klaim Turunan 5:** Sistem sesuai Klaim 1, di mana server aplikasi **(144)/(222)** secara otomatis menghitung Indeks Massa Tubuh (BMI) beserta keterangan klinis dan rentang berat badan ideal yang dibedakan berdasarkan jenis kelamin dan kelompok umur (`<18`, `18–59`, dan `≥60` tahun) **(352)**, serta merender komposit bitmap monokrom dual-logo institusi (`GS v 0`, `368×74` dot), kode `MED-{id_pasien}`, hasil pengukuran, dan keterangan BMI terbungkus 32 karakter/baris pada printer termal BLE/USB **(154)/(550)–(555)** baik pasca-sesi maupun berdasarkan filter satu hari atau rentang tanggal.

---

## ABSTRAK PATEN (≤ 200 KATA — STANDAR DJKI)

Invensi ini mengungkapkan suatu sistem koper monitoring kesehatan portabel terpadu (**MEDISYN**) **(100)** yang mengintegrasikan layar sentuh *Kiosk* 7 inci **(121)**, tiga klip penjepit jari sensor jalur I2C **(110)** (`AS7265x` 18-kanal, `MAX30102` PPG, dan `MLX90614` suhu inframerah), serta empat perangkat nirkabel *Bluetooth Low Energy* **(150)** (tensimeter manset, timbangan digital, stadiometer ultrasonik `ESP32-C3`, dan printer termal 58 mm) pada satu unit komputer papan tunggal Raspberry Pi 5 berkontainer *Docker* **(140)**. Konflik akses perangkat keras dicegah melalui kunci *mutex* bus I2C (`I2C_LOCK`) dan kunci radio BLE tunggal (`ble_adapter_lock`) mode *LE Only* **(141)** dengan orkestrasi asinkron melalui *broker* MQTT **(143)**. Estimasi non-invasif glukosa, kolesterol, dan asam urat menerapkan eliminasi 2 *frame* transien awal, penyaringan *outlier* *Interquartile Range* (IQR) per kanal, normalisasi L2, penyimpanan matriks mentah `N×18` ke PostgreSQL JSONB **(145)**, serta pelatihan ulang model *Machine Learning* secara lokal berbasis *Ground-Truth* **(455)**. Sistem dilengkapi pembatasan peran *Operator* khusus pendaftaran kode `MED-{id_pasien}`, penautan pembanding tensimeter manset terhadap PPG, kalkulasi BMI berbasis gender dan umur, serta pencetakan struk dual-logo ESC/POS dan sinkronisasi API layanan kesehatan.

---

## DAFTAR LAMPIRAN SCREENSHOT ANTARMUKA WEB (`03_SCREENSHOT_WEB/`)

Seluruh 20 tangkapan layar resolusi tinggi berikut juga telah dikompilasi ke dalam berkas PDF [`03_SCREENSHOT_WEB/Lampiran_Screenshot_Antarmuka_Web_MEDISYN.pdf`](03_SCREENSHOT_WEB/Lampiran_Screenshot_Antarmuka_Web_MEDISYN.pdf):

1. `01_Halaman_Login_Keyboard_Virtual.png` — Halaman Login & Keyboard Virtual Sentuh
2. `02_Dashboard_Admin.png` — Dashboard Utama (Hak Akses Admin)
3. `03_Dashboard_Operator_Terbatas.png` — Dashboard Terbatas Akun Operator (Khusus Input Pasien)
4. `04_Sidebar_Minimize_Logo_M.png` — Mode Minimize Sidebar Menampilkan Logo `M`
5. `05_Input_Pasien_Kode_MED_ID.png` — Formulir Input Pasien & Daftar Kode `MED-{id_pasien}`
6. `06_Mengukur_Detail_Pasien_MED_ID_dan_BMI.png` — Detail Pasien (`MED-{id}`, BMI & Keterangan di bawah Email)
7. `07_Mengukur_Pilih_Jenis_3in1.png` — Jendela Pilih Jenis Pengukuran (3-in-1 & Tombol Terkunci Abu-abu)
8. `08_Mengukur_Metode_Tensi_Omron_vs_Sensor.png` — Pilihan Metode Tensi (Omron BLE vs Sensor MAX30102)
9. `09_Mengukur_Modal_Antropometri_BLE.png` — Modal Antropometri BLE (`eufy T9120` / `bleScaleHeight`)
10. `10_Mengukur_Kartu_Hasil_dan_Kunci_Sidebar.png` — Kartu Hasil Pemeriksaan & Aksi Pasca-Sesi
11. `11_Data_Pengukuran_Daftar_Pasien_MED_ID.png` — Daftar Pasien di Menu Data Pengukuran (`MED-{id}`)
12. `12_Data_Pengukuran_Detail_Tabel_Scroll_BMI.png` — Detail Riwayat (Biodata `MED-{id}`, BMI, Tabel Scroll, Grafik)
13. `13_Data_Pengukuran_Modal_Cetak_1Hari_Range.png` — Modal Cetak Riwayat (Satu Hari / Range Waktu / Semua)
14. `14_Tambah_User_Operator.png` — Manajemen Tambah Akun Operator
15. `15_Pengaturan_I2C_dan_4_Perangkat_BLE.png` — Deteksi 3 Sensor I2C & Pairing 4 Perangkat BLE
16. `16_Pengaturan_Kalibrasi_Offset_dan_AutoKalibrasi.png` — Kalibrasi Offset 8 Parameter & Auto-Kalibrasi Omron
17. `17_Pengaturan_WiFi_dan_Endpoint_API.png` — Pengaturan WiFi, IP Unit, & Endpoint API Dinkes
18. `18_Evaluasi_AI_Metrik_Akurasi.png` — Kartu Metrik Akurasi Spektrometri 18-Kanal (`MAE`, `R²`, `RMSE`)
19. `19_Evaluasi_AI_Tabel_GroundTruth_Pagination.png` — Tabel Dataset ML & Ground-Truth (`Prev 1 2 3 ... Next`)
20. `20_Kontrol_Daya_Shutdown_Aman.png` — Halaman Kontrol Daya *Safe Shutdown* & *Restart*
