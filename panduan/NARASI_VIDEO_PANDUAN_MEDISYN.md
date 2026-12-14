# Naskah & Narasi Video Panduan Penggunaan MEDISYN (Edisi Lengkap v3.1)

Dokumen ini disusun berdasarkan **Buku Panduan Penggunaan Alat — Sistem Monitoring Kesehatan MEDISYN (Edisi Lengkap v3.1, 14 Halaman A4)** di [`Panduan_Penggunaan_MEDISYN.pdf`](./Panduan_Penggunaan_MEDISYN.pdf), mencakup **seluruh Bab 1 sampai Bab 11** tanpa keterangan durasi baca sensor.

Dokumen terdiri atas **3 bagian siap pakai**:
1. **Bagian 1 — Storyboard & Narasi Per Segmen** *(lengkap dengan estimasi timecode, referensi halaman PDF, arahan visual/B-Roll, teks layar, dan naskah narasi)*.
2. **Bagian 2 — Naskah *Voice-Over* Murni** *(bebas simbol kode/tabel, siap langsung dibaca di teleprompter atau ditempel ke AI Voice / TTS)*.
3. **Bagian 3 — Peta Pemecahan Video Pendek (Opsional)** *(jika ingin dipisah menjadi video khusus Operator dan video khusus Administrator)*.

---

## Metadata Produksi Video

| Parameter | Keterangan |
| :--- | :--- |
| **Judul Video** | Panduan Lengkap Penggunaan Alat Sistem Monitoring Kesehatan **MEDISYN** — FTC UDINUS (v3.1) |
| **Lembaga** | Fakultas Teknologi Cerdas (FTC) — Universitas Dian Nuswantoro (UDINUS) |
| **Estimasi Durasi Total** | ± 10 – 12 menit *(kecepatan baca natural ~135 kata/menit)* |
| **Gaya Bahasa** | Profesional, ramah, informatif, terstruktur langkah demi langkah |
| **Target Penonton** | Petugas kesehatan / kader lapangan (*Operator*), Administrator, serta tim peneliti / teknisi |
| **Sumber Acuan** | `panduan/Panduan_Penggunaan_MEDISYN.pdf` (Edisi Lengkap v3.1 — Desember 2026) |

---

## Bagian 1 — Storyboard & Narasi Per Segmen (Bab 1 s/d Bab 11)

### Segmen 1: Pembukaan & Pengenalan Sistem MEDISYN (`00:00 – 01:20`)
- **Referensi PDF**: Sampul & Bab 1 (Halaman 1–2)
- **Arahan Visual / B-Roll**:
  - *Opening motion graphic* menampilkan **Logo UDINUS** dan **Logo MEDISYN**, disusul *shot* koper portabel MEDISYN dibuka di atas meja pemeriksaan.
  - Tampilkan infografik 6 langkah alur kerja: `1. Pasang & Nyalakan → 2. Login → 3. Pilih Pasien → 4. Ukur Parameter → 5. Konfirmasi & Simpan → 6. Struk & Matikan`.
  - Tampilkan daftar 9 parameter pemeriksaan dengan ikon masing-masing sensor.
- **Teks Layar (*Lower Third*)**:
  - `MEDISYN — Medical System Integration | Fakultas Teknologi Cerdas (FTC) UDINUS`
  - `9 Parameter Kesehatan • 3 Klip Sensor Jari I2C • 4 Perangkat Nirkabel BLE`
- **Narasi (*Voice-Over*)**:
  > Selamat datang pada video panduan penggunaan alat Sistem Monitoring Kesehatan MEDISYN, atau Medical System Integration, karya Fakultas Teknologi Cerdas, Universitas Dian Nuswantoro.
  >
  > MEDISYN adalah koper pemeriksaan kesehatan portabel terpadu berbasis Raspberry Pi 5 yang menggabungkan layar sentuh Kiosk tujuh inci, tiga klip penjepit jari sensor optik dan suhu, serta ekosistem perangkat medis nirkabel Bluetooth Low Energy.
  >
  > Seluruh hasil pemeriksaan tersimpan aman secara lokal di database PostgreSQL, dapat langsung dicetak menggunakan printer struk Bluetooth, diekspor ke format Excel atau CSV, dikirim melalui email pasien, maupun disinkronkan ke server API Puskesmas dan Dinas Kesehatan.
  >
  > Dalam satu koper, MEDISYN mampu mengukur sembilan parameter kesehatan sekaligus: Gula Darah, Kolesterol Total, dan Asam Urat secara non-invasif melalui Klip Sensor 1; Saturasi Oksigen, Detak Jantung, dan estimasi Tekanan Darah melalui Klip Sensor 2 atau langsung dari Tensimeter Manset Digital Omron; Suhu Tubuh melalui Klip Sensor 3; serta Tinggi Badan dari stadiometer ultrasonik Bluetooth dan Berat Badan dari timbangan digital Bluetooth yang langsung menghitung Indeks Massa Tubuh secara otomatis.
  >
  > Selain dioperasikan lewat layar sentuh tujuh inci pada koper, aplikasi MEDISYN juga dapat diakses melalui browser laptop atau tablet pada jaringan WiFi yang sama di alamat `192.168.100.166:5000`.

---

### Segmen 2: Pengenalan Fisik Koper, 3 Klip Sensor, Pemasangan Kabel & Kontrol Daya (`01:20 – 03:15`)
- **Referensi PDF**: Bab 2 Bagian 1 & Bagian 2 (Halaman 3–4)
- **Arahan Visual / B-Roll**:
  - *Shot* koper *hardcase* tertutup → buka kedua pengait depan → perlihatkan bagian dalam: layar sentuh 7 inci di penutup atas, kompartemen penyimpanan depan (laci sensor), dan **Tombol Power Logam** di kanan atas dek bawah.
  - *Close-up* ketiga klip penjepit jari memperlihatkan label fisik di punggungnya: **`SENSOR 1`**, **`SENSOR 2`**, dan **`SENSOR 3`**.
  - *Close-up* tangan memasang **3 Soket Konektor Logam Berulir (*Aviation Plug*)** di sisi koper: tunjukkan celah lekukan (*notch*), dorong lurus, lalu putar cincin ulir searah jarum jam hingga kencang.
  - *Close-up* menekan **Tombol Power Logam** hingga menyala merah/oranye, lalu layar menampilkan halaman Login MEDISYN.
  - Tampilkan grafik peringatan merah: **Matikan Alat Wajib 2 Tahap (`Shutdown` di Layar → Tunggu Layar Padam → Baru Tekan Tombol Power Fisik)**.
- **Teks Layar**:
  - `KLIP SENSOR 1: Gula Darah • Asam Urat • Kolesterol`
  - `KLIP SENSOR 2: Detak Jantung • Saturasi Oksigen • Tekanan Darah`
  - `KLIP SENSOR 3: Suhu Tubuh`
  - `PENTING: Shutdown dari Layar Dahulu, Baru Matikan Tombol Power!`
- **Narasi (*Voice-Over*)**:
  > Sebelum mengoperasikan aplikasi, mari kita kenali bagian fisik koper portabel MEDISYN beserta prosedur pemasangan dan dayanya.
  >
  > Seluruh komputer utama, layar sentuh, catu daya, dan antarmuka sensor dilindungi koper hardcase tahan benturan agar aman dibawa bertugas ke Posyandu, Puskesmas, maupun kegiatan lapangan. Di bagian penutup atas terdapat layar sentuh tujuh inci yang bisa langsung dipakai tanpa mouse atau keyboard luar. Di bagian depan bawah terdapat laci kompartemen berlapis pelindung untuk menyimpan ketiga klip sensor, kabel, dan printer Bluetooth. Sedangkan di sisi kanan atas dek bawah terdapat Tombol Power Logam berindikator lampu LED.
  >
  > Di dalam laci tersedia tiga klip penjepit jari yang sudah diberi label jelas pada punggungnya. Klip Sensor 1 digunakan untuk Gula Darah, Asam Urat, dan Kolesterol—pastikan bantalan ujung jari menutup rapat jendela optik di dalam klip. Klip Sensor 2 digunakan untuk Detak Jantung, Saturasi Oksigen, dan Tekanan Darah mode sensor—jepitkan jari secara rileks tanpa menekan klip dari atas. Dan Klip Sensor 3 digunakan khusus untuk mengukur Suhu Tubuh secara inframerah.
  >
  > Untuk memasang kabel sensor, letakkan koper di meja datar dan pastikan Tombol Power masih dalam keadaan mati. Perhatikan bagian dalam ujung konektor logam berulir atau aviation plug. Sejajarkan celah lekukan pengarah dengan tonjolan pada soket di sisi koper, dorong masuk lurus hingga rapat tanpa memutar paksa batang kabelnya, lalu putar cincin pengunci searah jarum jam sampai kencang pada ketiga soket. Sebaliknya saat melepas, kendurkan cincin ulir berlawanan jarum jam terlebih dahulu baru tarik konektor lurus keluar.
  >
  > Setelah ketiga konektor terpasang rapat, tekan Tombol Power Logam hingga terkunci ke bawah dan lampu cincin LED menyala merah atau oranye. Tunggu beberapa saat sampai layar menyala dan menampilkan halaman Login MEDISYN secara otomatis. Apabila konektor sensor baru terpasang setelah alat terlanjur menyala, Anda cukup membuka menu Pengaturan dan menekan tombol Cek Ulang dan Re-Init Bus I2C.
  >
  > Yang sangat wajib diperhatikan adalah prosedur mematikan alat, yang harus dilakukan dalam dua tahap. Tahap pertama, dari layar sentuh, buka menu Shutdown, ketuk tombol merah Matikan Alat, pilih OK, lalu tunggu sampai layar benar-benar gelap. Tahap kedua, setelah layar padam sempurna, barulah tekan kembali Tombol Power Logam hingga naik dan lampu indikatornya mati. Jangan pernah menekan langsung Tombol Power fisik saat layar masih menyala, karena dapat merusak database rekam medis PostgreSQL dan sistem memori perangkat.

---

### Segmen 3: Halaman Login, Keyboard Sentuh & Menu Home (`03:15 – 04:15`)
- **Referensi PDF**: Bab 3 (Halaman 5)
- **Arahan Visual / B-Roll**:
  - *Screen capture* halaman **Login MEDISYN**: sentuh kolom `Username` → **Keyboard Virtual QWERTY** muncul otomatis → ketuk `Lanjut ⇥` → isi `Password` → ketuk `Selesai ✓` → ketuk `Masuk`.
  - Tampilkan halaman **Menu `Home` (Dashboard)**: sorot kartu *Total Pasien Terdaftar*, *Total Sesi Pengukuran*, *Pengukuran Hari Ini*, dan 3 tombol pintas.
  - Demonstrasikan tombol garis tiga (`☰`) untuk melipat *sidebar* menjadi ikon huruf **`M` MEDISYN**, lalu ketuk ikon **`M`** untuk membuka penuh kembali.
- **Teks Layar**:
  - `Akun Operator: operator / operator123 | Akun Admin: admin / admin123`
  - `Ketuk ☰ untuk Minimize Sidebar (Ikon M)`
- **Narasi (*Voice-Over*)**:
  > Setelah alat menyala, layar akan menampilkan halaman Login. MEDISYN membedakan dua hak akses: akun Operator yang khusus bertugas mengisi pendaftaran data pasien baru, serta akun Administrator yang memiliki akses penuh untuk melakukan pengukuran kesehatan, mengelola data riwayat, pengaturan hardware, WiFi, kalibrasi, Evaluasi AI, hingga Shutdown.
  >
  > Saat Anda menyentuh kolom Username, papan ketik sentuh QWERTY akan muncul otomatis di bagian bawah layar. Papan ketik ini juga pintar—ketika Anda menyentuh kolom angka seperti NIK, tampilannya langsung berubah menjadi Numpad Angka. Cukup masukkan akun petugas, gunakan tombol Lanjut untuk berpindah ke kolom Password, tekan Selesai, lalu ketuk tombol biru Masuk.
  >
  > Begitu berhasil login, Anda akan masuk ke menu Home atau Dashboard utama. Di sini tampil ringkasan Total Pasien Terdaftar, Total Sesi Pengukuran, dan Pengukuran Hari Ini, beserta tiga tombol pintas: Daftar Pasien Baru, Mulai Pengukuran, dan Lihat Data Pengukuran. Jika ingin area layar terasa lebih lega, ketuk ikon garis tiga di samping logo MEDISYN untuk melipat sidebar menjadi ikon huruf M saja. Ketuk kembali ikon huruf M tersebut kapan saja untuk membuka menu secara penuh.

---

### Segmen 4: Menu Input Pasien & Memulai Sesi Pemeriksaan (`04:15 – 05:15`)
- **Referensi PDF**: Bab 4 (Halaman 6)
- **Arahan Visual / B-Roll**:
  - *Screen capture* menu **`Input Pasien`**: pengisian Nama, NIK 16 digit (Numpad muncul), Tanggal Lahir, Jenis Kelamin, No. HP, Email (opsional), lalu demonstrasikan fitur **Autocomplete** Provinsi, Kecamatan, dan Kelurahan, isi Alamat Detail, klik **`Simpan Data Pasien`**.
  - *Screen capture* menu **`Mengukur`**: muncul jendela **Status Pasien** (`Belum, Pasien Baru` vs `Ya, Pasien Lama`). Demonstrasikan klik `Ya, Pasien Lama` → ketik 2 huruf nama/NIK → pilih pasien → muncul kotak **Detail Pasien** → klik **`Pilih / Mulai Pengukuran`**.
- **Teks Layar**:
  - `Input Pasien: Umur Dihitung Otomatis + Autocomplete Wilayah`
  - `Menu Mengukur: Cek Pasien Baru / Lama agar Bebas Duplikasi NIK`
- **Narasi (*Voice-Over*)**:
  > Untuk mendaftarkan pasien yang baru pertama kali datang, buka menu Input Pasien di sidebar kiri. Lengkapi Nama Lengkap, NIK enam belas digit, Tanggal Lahir—yang otomatis menghitung umur pasien—Jenis Kelamin, Nomor HP atau WhatsApp, serta Email apabila ingin mengirimkan hasil ke email pasien.
  >
  > Pada kolom Provinsi, Kecamatan, dan Kelurahan, cukup ketik sebagian nama wilayah lalu pilih dari daftar dropdown otomatis yang muncul. Fitur autocomplete ini menjaga penulisan nama wilayah selalu seragam saat dikirim ke server Puskesmas atau Dinas Kesehatan. Setelah melengkapi alamat detail, tekan tombol biru Simpan Data Pasien.
  >
  > Selanjutnya, untuk memulai pemeriksaan, buka menu Mengukur. Sistem akan memunculkan jendela Status Pasien. Jika pasien belum terdaftar, pilih tombol hijau Belum, Pasien Baru. Jika pasien sudah pernah terdaftar sebelumnya, pilih tombol biru Ya, Pasien Lama, ketik minimal dua huruf nama atau NIK pada kotak pencarian, lalu pilih nama pasien yang sesuai. Dengan alur ini, seluruh riwayat kunjungan tercatat rapi pada satu rekam medis yang sama tanpa duplikasi NIK. Setelah kotak Detail Pasien tampil di layar, tekan tombol biru Pilih atau Mulai Pengukuran.

---

### Segmen 5: Menu Mengukur — 3 Klip Sensor, Tensimeter Omron & Antropometri BLE (`05:15 – 07:35`)
- **Referensi PDF**: Bab 5 Bagian 1 & Bagian 2 (Halaman 7–8)
- **Arahan Visual / B-Roll**:
  - *Screen capture* jendela **Pilih Jenis Pengukuran**: tunjukkan tombol paket cepat (`Spektro 3-in-1`, `Oximeter 3-in-1`), tombol parameter tunggal, serta contoh tombol yang sudah berubah **abu-abu (*grey*)** setelah selesai.
  - *Cutaway* pemasangan **Klip `SENSOR 1`** di jari pasien → klik `Spektro 3-in-1` → `OK, Mulai Scan` → jari diam rileks hingga hasil muncul.
  - *Screen capture* modal **Pilih Metode Tekanan Darah**:
    - Tunjukkan pemasangan manset **Omron HEM-7156T** sejajar jantung → klik `Gunakan Tensimeter Omron` di layar dulu → tekan `START/STOP` di unit Omron → nilai `SYS/DIA` dan `BPM` masuk bersamaan.
    - Tunjukkan opsi `Gunakan Sensor MAX30102` (Klip `SENSOR 2`) dan tombol `+ Bandingkan Sensor` untuk kalibrasi ganda.
  - *Cutaway* **Klip `SENSOR 2`** (`Oximeter 3-in-1`) dengan tangan rileks di meja, lalu **Klip `SENSOR 3`** (`Suhu Tubuh`).
  - *Cutaway* **Timbangan BLE `eufy T9120`**: klik `Berat Badan → Baca dari BLE` → pasien naik ke timbangan hingga angka mengunci.
  - *Cutaway* **Alat Ukur Tinggi Badan BLE `bleScaleHeight`** (ESP32-C3 + HC-SR04 + OLED 0.91" + 3 tombol):
    - Tahan **Tombol 2 (`KALIBRASI`)** pada lantai kosong → `AUTO-TARE` (`0.0 cm`).
    - Klik `Tinggi Badan → Baca dari BLE` di layar → pasien berdiri tegak hingga OLED tampil `STABIL` → tekan **Tombol 1 (`UKUR / HOLD`)** → angka langsung masuk ke layar MEDISYN.
    - Tekan **Tombol 3 (`RESET`)** untuk melepas `HOLD` ke mode `LIVE` bagi pasien berikutnya.
- **Teks Layar**:
  - `Klip SENSOR 1: Spektro 3-in-1 (Gula • Kolesterol • Asam Urat)`
  - `Tekanan Darah: Omron HEM-7156T (BLE) atau Klip SENSOR 2 (+ Mode Pembanding)`
  - `Antropometri BLE: eufy T9120 (Berat) & bleScaleHeight (Tinggi — 3 Tombol Fisik)`
- **Narasi (*Voice-Over*)**:
  > Di dalam jendela Pilih Jenis Pengukuran, petugas dapat memeriksa menggunakan Paket Cepat tiga-in-satu agar lebih efisien, maupun memilih parameter satu per satu. Setiap parameter yang sudah selesai dan dikonfirmasi akan otomatis berubah warna menjadi abu-abu agar tidak terukur ulang tanpa sengaja.
  >
  > Pertama, pemeriksaan Gula Darah, Kolesterol Total, dan Asam Urat menggunakan Klip Sensor 1. Pastikan ujung jari pasien bersih dan kering, lalu jepitkan Klip Sensor 1 hingga bantalan jari menutup rapat lubang optik agar cahaya luar tidak bocor masuk. Pilih Spektro tiga-in-satu atau tombol satuan, tekan OK Mulai Scan, dan pertahankan jari tetap diam rileks sampai lampu sensor padam dan hasilnya tampil.
  >
  > Kedua, pemeriksaan Tekanan Darah yang menyediakan dua metode. Pada metode Tensimeter Omron Bluetooth, pasang manset di lengan atas pasien sejajar jantung, klik Gunakan Tensimeter Omron pada layar MEDISYN terlebih dahulu, baru tekan tombol fisik START pada unit Omron. Begitu pemompaan selesai, nilai tekanan darah sistolik, diastolik, sekaligus Detak Jantung atau BPM akan langsung terisi otomatis ke layar. Alternatifnya, Anda juga bisa memilih metode estimasi tanpa manset menggunakan Klip Sensor 2—jepitkan jari secara rileks tanpa menekan klip dari atas lalu mulai scan. Jika ingin merekam kedua metode sekaligus sebagai pasangan data kalibrasi, cukup tekan tombol Bandingkan Sensor pada kartu hasil Tekanan Darah.
  >
  > Ketiga, pemeriksaan Oximeter SpO2 dan Detak Jantung menggunakan Klip Sensor 2, serta Suhu Tubuh menggunakan Klip Sensor 3. Caranya serupa: posisikan tangan pasien tenang di atas meja, jepitkan klip sensor yang sesuai, pilih tombol parameternya, lalu tekan OK Mulai Scan hingga pembacaan selesai.
  >
  > Keempat, pengukuran Antropometri Berat Badan dan Tinggi Badan, yang bisa dilakukan nirkabel melalui Bluetooth maupun ketik manual. Untuk Berat Badan, pilih Baca dari BLE lalu persilakan pasien naik ke timbangan digital eufy T9120 hingga angka stabil dan terkunci otomatis.
  >
  > Sedangkan untuk Tinggi Badan, gunakan stadiometer ultrasonik Bluetooth bleScaleHeight yang dilengkapi layar OLED dan tiga tombol fisik. Sebelum digunakan pertama kali, kosongkan area di bawah sensor hingga lantai, lalu tahan Tombol dua Kalibrasi sampai layar OLED menampilkan Auto-Tare dan nol koma nol sentimeter—kalibrasi ini langsung tersimpan permanen. Saat memeriksa pasien, klik Tinggi Badan lalu Baca dari BLE di layar MEDISYN, minta pasien berdiri tegak di bawah sensor hingga layar OLED menunjukkan status STABIL, lalu tekan Tombol satu Ukur untuk mengunci dan mengirim angka tinggi badan ke MEDISYN. Setelah data masuk, cukup tekan Tombol tiga Reset agar alat siap mengukur pasien berikutnya. Anda juga dapat mengklik singkat Tombol dua untuk koreksi tinggi tiang manual dengan Tombol satu dan Tombol tiga, atau mengganti tampilan mode tinggi dan jarak lewat Tombol tiga.

---

### Segmen 6: Konfirmasi Kartu Hasil, BMI Otomatis, Kunci Sidebar & Cetak Struk Bluetooth (`07:35 – 08:40`)
- **Referensi PDF**: Bab 6 (Halaman 9)
- **Arahan Visual / B-Roll**:
  - *Screen capture* layar 9 kartu hasil berwarna dengan status klasifikasi klinis normal/waspada/tinggi.
  - Sorot ikon gembok (`🔒`) pada *sidebar* kiri (menu terkunci selama sesi aktif).
  - Sorot kotak **Detail Pasien (di bawah Email)** yang otomatis menampilkan nilai **BMI (IMT)** beserta keterangan status gizi berdasarkan jenis kelamin, umur, berat, dan tinggi badan.
  - Klik **`✓ Selesai → Ya, Sudah Sesuai`** → buka `Pilih / Mulai Pengukuran` → klik tombol merah **`Simpan & Selesai Sesi`** (gembok sidebar terbuka).
  - Klik **`Print Data`** → *cutaway* **POS Printer 58 MP58 (`RPP02N`)** mencetak struk kertas termal secara nirkabel → *close-up* hasil struk memperlihatkan **Logo UDINUS & Logo MEDISYN**, 9 parameter, serta **BMI & Keterangan**.
- **Teks Layar**:
  - `Kunci Sesi Sidebar (🔒): Anti Salah Pencet Selama Pemeriksaan`
  - `BMI (IMT) & Keterangan Otomatis Berdasarkan Gender, Umur, Berat & Tinggi`
  - `Struk Termal BLE (MP58): Logo UDINUS + MEDISYN & Keterangan BMI`
- **Narasi (*Voice-Over*)**:
  > Seluruh hasil pemeriksaan akan tampil pada sembilan kartu berwarna lengkap dengan klasifikasi klinis otomatis, seperti Normal, Waspada, Hipoglikemia, Hipertensi, Bradikardia, hingga Demam, sesuai tabel nilai rujukan medis MEDISYN.
  >
  > Perhatikan pula ikon gembok di sidebar kiri. Selama sesi pemeriksaan masih berjalan, menu navigasi otomatis dikunci agar petugas tidak salah menekan halaman lain dan kehilangan data ukur.
  >
  > Begitu Tinggi Badan dan Berat Badan terisi, sistem otomatis menghitung Indeks Massa Tubuh atau BMI lengkap dengan keterangannya—yang disesuaikan dengan jenis kelamin, kelompok umur, berat, dan tinggi badan pasien—dan menampilkannya tepat di kotak Detail Pasien di bawah kolom Email.
  >
  > Pada setiap kartu hasil, petugas dapat menekan Ulang bila ingin mengukur kembali, atau menekan Selesai lalu Ya, Sudah Sesuai untuk mengunci nilainya. Setelah seluruh parameter tuntas, buka kembali jendela Pilih Pengukuran dan tekan tombol merah Simpan dan Selesai Sesi. Data tersimpan ke database dan kunci sidebar otomatis terbuka. Terakhir, ketuk tombol Print Data untuk mencetak struk secara nirkabel melalui POS Printer 58 MP58, lengkap dengan Logo UDINUS, Logo MEDISYN, seluruh angka pemeriksaan, serta nilai dan keterangan BMI.

---

### Segmen 7: Menu Data Pengukuran, Riwayat Tabel Scroll, Print 1 Hari/Range & Kirim API (`08:40 – 09:40`)
- **Referensi PDF**: Bab 7 (Halaman 10)
- **Arahan Visual / B-Roll**:
  - *Screen capture* menu **`Data Pengukuran`**: tunjukkan kotak cari Nama/NIK, filter rentang tanggal, tombol `Edit`, `Delete`, `Export`, `Export Selected`, `Export All`, serta tombol hijau **`Kirim Data`** ke API Puskesmas/Dinkes.
  - Klik salah satu nama pasien → tampil halaman **Detail Riwayat**: demonstrasikan menggeser (*scroll*) tabel riwayat dengan kolom **BMI & Keterangan**, melihat **Grafik Tren**, memilih filter cepat (`Hari Ini`, `1 Minggu`, `1 Bulan`), filter **`1 Hari`**, atau **`Range`** tanggal, lalu klik **`Print Data (1 Hari / Range)`** (tunjukkan pilihan cetak ke Printer Struk BLE/USB maupun Laporan Tabel/PDF Browser berlogo UDINUS & MEDISYN).
- **Teks Layar**:
  - `Data Pengukuran: Filter • Ekspor CSV • Kirim API Puskesmas/Dinkes`
  - `Detail Riwayat: Tabel Scrollable • Grafik Tren • Print 1 Hari / Range Waktu`
- **Narasi (*Voice-Over*)**:
  > Semua riwayat pemeriksaan dapat dikelola melalui menu Data Pengukuran. Di sini petugas dapat mencari pasien berdasarkan nama atau NIK, menyaring berdasarkan rentang waktu, mengubah biodata lewat tombol Edit, maupun mengunduh laporan ke format CSV—baik untuk satu pasien, beberapa pasien terpilih lewat Export Selected, maupun seluruh database lewat Export All.
  >
  > Apabila koper sudah terhubung ke internet melalui WiFi, klik tombol hijau Kirim Data, pilih Puskesmas tujuan, lalu konfirmasi untuk mengunggah rekam medis langsung ke server API Dinas Kesehatan.
  >
  > Dengan mengetuk salah satu nama pasien, Anda akan masuk ke halaman Detail Riwayat. Seluruh kunjungan pasien tersaji dalam tabel rapi yang bisa digeser secara halus lengkap dengan kolom BMI dan keterangannya, disertai kurva grafik tren perkembangan kesehatan. Anda juga dapat memfilter kunjungan untuk satu hari tertentu atau rentang tanggal tertentu, lalu menekan tombol Print Data untuk mencetak ringkasan satu hari, rentang waktu, maupun per baris kunjungan—baik ke printer struk Bluetooth maupun sebagai laporan PDF browser yang sudah dilengkapi Logo UDINUS, Logo MEDISYN, serta keterangan BMI.

---

### Segmen 8: Menu Khusus Admin — Tambah User, Pengaturan 4 BLE, Kalibrasi & WiFi (`09:40 – 11:00`)
- **Referensi PDF**: Bab 8 & Bab 9 (Halaman 11–12)
- **Arahan Visual / B-Roll**:
  - *Screen capture* menu **`Tambah User`** (badge `KHUSUS ADMIN`): isi Nama Lengkap, Username tanpa spasi, Password → klik `+ Tambah Operator`.
  - *Screen capture* menu **`Pengaturan`**:
    - Panel **Sensor I2C** (3 kartu hijau `0x5A`, `0x57`, `0x49` + tombol `Cek Ulang & Re-Init Bus I2C`).
    - Panel **4 Perangkat BLE**: **POS Printer 58 MP58** (`Scan & Hubungkan` / `Test Print`), **Tensimeter Omron** (tahan tombol BT hingga `-P-` → `Scan & Pair Omron`), **Timbangan `eufy T9120`** (injak sebentar hingga LED menyala → `Scan & Cek Koneksi`), dan **Tinggi Badan `bleScaleHeight`** (`Scan & Cek Koneksi` / `Simpan MAC`).
    - Panel **Kalibrasi Offset Sensor MEDISYN** (`+`/`−` 8 parameter + `Simpan Kalibrasi` + **`Auto-Kalibrasi Tensi & BPM dari Data Omron`** + `Reset Semua ke 0`).
    - Panel **Koneksi WiFi** (`Scan` → pilih SSID → Password → `Connect` + info *Current Network* & *IP Address*) serta **Konfigurasi Endpoint API Dinas Kesehatan** di bagian atas halaman.
- **Teks Layar**:
  - `Khusus Admin: Tambah Operator • Cek Bus I2C • Pairing 4 Perangkat BLE`
  - `Kalibrasi Offset (+/-) • Auto-Kalibrasi Omron • WiFi & Endpoint API`
- **Narasi (*Voice-Over*)**:
  > Berikutnya adalah menu khusus Administrator. Pertama, menu Tambah User untuk membuat akun tersendiri bagi petugas meja pendaftaran dengan hak akses Operator yang fokus mengisi data pasien baru tanpa dapat menjalankan pengukuran atau mengubah setelan sistem.
  >
  > Kedua, menu Pengaturan. Pada panel deteksi perangkat keras, pastikan ketiga kartu sensor I2C berwarna hijau. Bila kabel sensor baru dipasang setelah koper menyala, cukup tekan Cek Ulang dan Re-Init Bus I2C. Di sebelahnya tersedia kontrol penuh untuk keempat perangkat Bluetooth: klik Scan dan Hubungkan serta Test Print untuk POS Printer MP58; tahan tombol Bluetooth pada Omron hingga tampil kode strip-P-strip lalu klik Scan dan Pair Omron; dan untuk timbangan eufy T9120 maupun alat ukur tinggi bleScaleHeight, cukup aktifkan perangkatnya lalu tekan Scan dan Cek Koneksi, atau simpan alamat MAC baru apabila unit diganti.
  >
  > Menggulir ke bawah, terdapat panel Kalibrasi Offset untuk menyesuaikan koreksi plus atau minus delapan parameter terhadap alat pembanding laboratorium tanpa perlu mengubah kode program, lengkap dengan tombol Auto-Kalibrasi Tensi dan BPM otomatis dari data Omron. Di halaman ini pula, Admin dapat menghubungkan koper ke jaringan WiFi melalui tombol Scan dan melihat IP Address aktif perangkat, serta mengatur alamat URL server tujuan pada panel Konfigurasi Endpoint API Dinas Kesehatan di bagian atas.

---

### Segmen 9: Menu Evaluasi AI, Ground-Truth & Pelatihan Machine Learning (`11:00 – 11:45`)
- **Referensi PDF**: Bab 10 (Halaman 13)
- **Arahan Visual / B-Roll**:
  - *Screen capture* menu **`Evaluasi AI`**:
    - Kartu metrik akurasi (`Akurasi %`, `MAE`, `R²`, `RMSE`) + tombol `Export CSV Ground-Truth` & `Cetak Laporan`.
    - Panel pembanding `MAX30102` vs `Omron` (`Fine-Tune Model ML Gelombang PPG vs Omron`).
    - Tabel data rapi di layar `1024×600` (tanpa geser kanan) dengan 10 baris per halaman & navigasi **`Prev 1 2 3 ... Next`**, input nilai `Ground-Truth`, pilih sumber alat, klik `Simpan`, dan tombol oranye **`Latih ML Gula / Kolesterol / Asam Urat`**.
- **Teks Layar**:
  - `Evaluasi AI: Metrik MAE, R², RMSE • Tabel Pagination Prev 1 2 3 ... Next`
  - `Input Ground-Truth (Min. 8 Sampel) → Latih Ulang Model Machine Learning`
- **Narasi (*Voice-Over*)**:
  > Menu khusus Admin terakhir untuk peningkatan akurasi adalah Evaluasi AI. Di bagian atas tampil indikator performa ilmiah pembacaan spektrometri Klip Sensor 1, meliputi persentase akurasi, MAE, R-kuadrat, dan RMSE, lengkap dengan tombol Cetak Laporan siap arsip.
  >
  > Seluruh data mentah sensor tersimpan otomatis sebagai dataset penelitian. Admin dapat melakukan fine-tuning model gelombang PPG terhadap data pembanding Omron, meninjau tabel data yang kini tertata rapi sepuluh baris per halaman dengan navigasi Prev satu dua tiga titik-titik Next tanpa perlu menggeser layar ke kanan, serta memasukkan nilai pembanding alat standar pada kolom Ground-Truth. Setelah terkumpul minimal delapan sampel berlabel Ground-Truth, cukup tekan tombol oranye Latih ML Gula, Kolesterol, atau Asam Urat untuk memperbarui model kecerdasan buatan langsung di dalam perangkat, atau unduh dataset mentahnya dalam format CSV dan JSON.

---

### Segmen 10: Shutdown, Logout, Troubleshooting Lapangan & Penutup (`11:45 – 12:30`)
- **Referensi PDF**: Bab 11 (Halaman 14)
- **Arahan Visual / B-Roll**:
  - *Screen capture* menu **`Logout`** (pergantian petugas) dan menu **`Shutdown`** (`Batal`, tombol kuning `Restart Alat`, tombol merah `Matikan Alat`).
  - *Cutaway* ringkas 4 tips *troubleshooting* di lapangan (tangan rileks pada Klip Sensor 2, rapatkan jari pada Klip Sensor 1, klik layar dulu baru tekan `START` Omron, pastikan kertas termal printer & kunci gembok sidebar).
  - *Closing shot*: layar mati gelap → tangan menekan **Tombol Power Logam** hingga lampu LED padam → rapikan ketiga klip sensor ke laci depan dan tutup koper MEDISYN → *End Screen* Logo **MEDISYN** & **FTC UDINUS**.
- **Teks Layar**:
  - `Shutdown Aman: Menu Shutdown → Matikan Alat → Layar Gelap → Tombol Power`
  - `Database Adminer (Teknisi): http://192.168.100.166:8080`
  - `MEDISYN — Fakultas Teknologi Cerdas (FTC) UDINUS`
- **Narasi (*Voice-Over*)**:
  > Apabila terjadi pergantian petugas jaga, cukup tekan menu Logout di bagian bawah sidebar untuk kembali ke halaman Login. Bila menemui kendala di lapangan, ingat beberapa langkah penanganan cepat berikut: jika pembacaan Klip Sensor 2 tidak stabil, pastikan klip tidak ditekan dari atas dan tangan rileks di meja; jika Klip Sensor 1 gagal mendeteksi jari, rapatkan bantalan jari pada jendela optik atau jalankan Cek Ulang Bus I2C di Pengaturan; jika data Omron belum masuk, pastikan tombol di layar MEDISYN diklik lebih dulu sebelum menekan START pada manset; jika printer belum mencetak, periksa daya baterai serta posisi sisi licin kertas termal; dan jika sidebar memunculkan ikon gembok, akhiri sesi dengan menekan Simpan dan Selesai Sesi atau Ganti Pasien Lain. Bagi teknisi dan peneliti, database mentah juga dapat diakses melalui Adminer di port 8080.
  >
  > Setelah seluruh tugas pelayanan selesai, jalankan prosedur mematikan daya dua tahap: buka menu Shutdown, pilih tombol merah Matikan Alat, konfirmasi OK, tunggu hingga layar benar-benar gelap, barulah tekan Tombol Power Logam sampai lampu indikatornya padam. Lepas konektor ulir dengan rapi, simpan kembali ketiga klip sensor ke dalam laci depan, dan tutup koper.
  >
  > Demikian panduan lengkap penggunaan Sistem Monitoring Kesehatan MEDISYN, Fakultas Teknologi Cerdas, Universitas Dian Nuswantoro. Terima kasih dan selamat bertugas.

---

## Bagian 2 — Naskah *Voice-Over* Murni (Siap *Teleprompter* / TTS)

> *Salin teks di bawah ini langsung ke teleprompter atau mesin Text-to-Speech (TTS). Seluruh angka teknis dan nama perangkat sudah ditulis agar nyaman diucapkan secara natural.*

**[Segmen 1 — Pembukaan & Pengenalan]**
Selamat datang pada video panduan penggunaan alat Sistem Monitoring Kesehatan MEDISYN, atau Medical System Integration, karya Fakultas Teknologi Cerdas, Universitas Dian Nuswantoro. MEDISYN adalah koper pemeriksaan kesehatan portabel terpadu berbasis Raspberry Pi 5 yang menggabungkan layar sentuh Kiosk tujuh inci, tiga klip penjepit jari sensor optik dan suhu, serta ekosistem perangkat medis nirkabel Bluetooth Low Energy. Seluruh hasil pemeriksaan tersimpan aman secara lokal di database PostgreSQL, dapat langsung dicetak menggunakan printer struk Bluetooth, diekspor ke format Excel atau CSV, dikirim melalui email pasien, maupun disinkronkan ke server API Puskesmas dan Dinas Kesehatan.

Dalam satu koper, MEDISYN mampu mengukur sembilan parameter kesehatan sekaligus: Gula Darah, Kolesterol Total, dan Asam Urat secara non-invasif melalui Klip Sensor 1; Saturasi Oksigen, Detak Jantung, dan estimasi Tekanan Darah melalui Klip Sensor 2 atau langsung dari Tensimeter Manset Digital Omron; Suhu Tubuh melalui Klip Sensor 3; serta Tinggi Badan dari stadiometer ultrasonik Bluetooth dan Berat Badan dari timbangan digital Bluetooth yang langsung menghitung Indeks Massa Tubuh secara otomatis. Selain dioperasikan lewat layar sentuh tujuh inci pada koper, aplikasi MEDISYN juga dapat diakses melalui browser laptop atau tablet pada jaringan WiFi yang sama di alamat 192 titik 168 titik 100 titik 166 port 5000.

**[Segmen 2 — Fisik Koper, 3 Klip Sensor, Pemasangan & Kontrol Daya]**
Sebelum mengoperasikan aplikasi, mari kita kenali bagian fisik koper portabel MEDISYN beserta prosedur pemasangan dan dayanya. Seluruh komputer utama, layar sentuh, catu daya, dan antarmuka sensor dilindungi koper hardcase tahan benturan agar aman dibawa bertugas ke Posyandu, Puskesmas, maupun kegiatan lapangan. Di bagian penutup atas terdapat layar sentuh tujuh inci yang bisa langsung dipakai tanpa mouse atau keyboard luar. Di bagian depan bawah terdapat laci kompartemen berlapis pelindung untuk menyimpan ketiga klip sensor, kabel, dan printer Bluetooth. Sedangkan di sisi kanan atas dek bawah terdapat Tombol Power Logam berindikator lampu LED.

Di dalam laci tersedia tiga klip penjepit jari yang sudah diberi label jelas pada punggungnya. Klip Sensor 1 digunakan untuk Gula Darah, Asam Urat, dan Kolesterol—pastikan bantalan ujung jari menutup rapat jendela optik di dalam klip. Klip Sensor 2 digunakan untuk Detak Jantung, Saturasi Oksigen, dan Tekanan Darah mode sensor—jepitkan jari secara rileks tanpa menekan klip dari atas. Dan Klip Sensor 3 digunakan khusus untuk mengukur Suhu Tubuh secara inframerah.

Untuk memasang kabel sensor, letakkan koper di meja datar dan pastikan Tombol Power masih dalam keadaan mati. Perhatikan bagian dalam ujung konektor logam berulir atau aviation plug. Sejajarkan celah lekukan pengarah dengan tonjolan pada soket di sisi koper, dorong masuk lurus hingga rapat tanpa memutar paksa batang kabelnya, lalu putar cincin pengunci searah jarum jam sampai kencang pada ketiga soket. Sebaliknya saat melepas, kendurkan cincin ulir berlawanan jarum jam terlebih dahulu baru tarik konektor lurus keluar.

Setelah ketiga konektor terpasang rapat, tekan Tombol Power Logam hingga terkunci ke bawah dan lampu cincin LED menyala merah atau oranye. Tunggu beberapa saat sampai layar menyala dan menampilkan halaman Login MEDISYN secara otomatis. Apabila konektor sensor baru terpasang setelah alat terlanjur menyala, Anda cukup membuka menu Pengaturan dan menekan tombol Cek Ulang dan Re-Init Bus I2C.

Yang sangat wajib diperhatikan adalah prosedur mematikan alat, yang harus dilakukan dalam dua tahap. Tahap pertama, dari layar sentuh, buka menu Shutdown, ketuk tombol merah Matikan Alat, pilih OK, lalu tunggu sampai layar benar-benar gelap. Tahap kedua, setelah layar padam sempurna, barulah tekan kembali Tombol Power Logam hingga naik dan lampu indikatornya mati. Jangan pernah menekan langsung Tombol Power fisik saat layar masih menyala, karena dapat merusak database rekam medis PostgreSQL dan sistem memori perangkat.

**[Segmen 3 — Login, Keyboard Sentuh & Menu Home]**
Setelah alat menyala, layar akan menampilkan halaman Login. MEDISYN membedakan dua hak akses: akun Operator yang khusus bertugas mengisi pendaftaran data pasien baru, serta akun Administrator yang memiliki akses penuh untuk melakukan pengukuran kesehatan, mengelola riwayat, pengaturan hardware, WiFi, kalibrasi, Evaluasi AI, dan Shutdown. Saat Anda menyentuh kolom Username, papan ketik sentuh QWERTY akan muncul otomatis di bagian bawah layar. Papan ketik ini juga pintar—ketika Anda menyentuh kolom angka seperti NIK, tampilannya langsung berubah menjadi Numpad Angka. Cukup masukkan akun petugas, gunakan tombol Lanjut untuk berpindah ke kolom Password, tekan Selesai, lalu ketuk tombol biru Masuk.

Begitu berhasil login, Anda akan masuk ke menu Home atau Dashboard utama. Di sini tampil ringkasan Total Pasien Terdaftar, Total Sesi Pengukuran, dan Pengukuran Hari Ini, beserta tiga tombol pintas: Daftar Pasien Baru, Mulai Pengukuran, dan Lihat Data Pengukuran. Jika ingin area layar terasa lebih lega, ketuk ikon garis tiga di samping logo MEDISYN untuk melipat sidebar menjadi ikon huruf M saja. Ketuk kembali ikon huruf M tersebut kapan saja untuk membuka menu secara penuh.

**[Segmen 4 — Input Pasien & Status Pasien]**
Untuk mendaftarkan pasien yang baru pertama kali datang, buka menu Input Pasien di sidebar kiri. Lengkapi Nama Lengkap, NIK enam belas digit, Tanggal Lahir—yang otomatis menghitung umur pasien—Jenis Kelamin, Nomor HP atau WhatsApp, serta Email apabila ingin mengirimkan hasil ke email pasien. Pada kolom Provinsi, Kecamatan, dan Kelurahan, cukup ketik sebagian nama wilayah lalu pilih dari daftar dropdown otomatis yang muncul. Fitur autocomplete ini menjaga penulisan nama wilayah selalu seragam saat dikirim ke server Puskesmas atau Dinas Kesehatan. Setelah melengkapi alamat detail, tekan tombol biru Simpan Data Pasien.

Selanjutnya, untuk memulai pemeriksaan, buka menu Mengukur. Sistem akan memunculkan jendela Status Pasien. Jika pasien belum terdaftar, pilih tombol hijau Belum, Pasien Baru. Jika pasien sudah pernah terdaftar sebelumnya, pilih tombol biru Ya, Pasien Lama, ketik minimal dua huruf nama atau NIK pada kotak pencarian, lalu pilih nama pasien yang sesuai. Dengan alur ini, seluruh riwayat kunjungan tercatat rapi pada satu rekam medis yang sama tanpa duplikasi NIK. Setelah kotak Detail Pasien tampil di layar, tekan tombol biru Pilih atau Mulai Pengukuran.

**[Segmen 5 — Pengukuran Klip Sensor, Omron & Antropometri BLE]**
Di dalam jendela Pilih Jenis Pengukuran, petugas dapat memeriksa menggunakan Paket Cepat tiga-in-satu agar lebih efisien, maupun memilih parameter satu per satu. Setiap parameter yang sudah selesai dan dikonfirmasi akan otomatis berubah warna menjadi abu-abu agar tidak terukur ulang tanpa sengaja.

Pertama, pemeriksaan Gula Darah, Kolesterol Total, dan Asam Urat menggunakan Klip Sensor 1. Pastikan ujung jari pasien bersih dan kering, lalu jepitkan Klip Sensor 1 hingga bantalan jari menutup rapat lubang optik agar cahaya luar tidak bocor masuk. Pilih Spektro tiga-in-satu atau tombol satuan, tekan OK Mulai Scan, dan pertahankan jari tetap diam rileks sampai lampu sensor padam dan hasilnya tampil.

Kedua, pemeriksaan Tekanan Darah yang menyediakan dua metode. Pada metode Tensimeter Omron Bluetooth, pasang manset di lengan atas pasien sejajar jantung, klik Gunakan Tensimeter Omron pada layar MEDISYN terlebih dahulu, baru tekan tombol fisik START pada unit Omron. Begitu pemompaan selesai, nilai tekanan darah sistolik, diastolik, sekaligus Detak Jantung atau BPM akan langsung terisi otomatis ke layar. Alternatifnya, Anda juga bisa memilih metode estimasi tanpa manset menggunakan Klip Sensor 2—jepitkan jari secara rileks tanpa menekan klip dari atas lalu mulai scan. Jika ingin merekam kedua metode sekaligus sebagai pasangan data kalibrasi, cukup tekan tombol Bandingkan Sensor pada kartu hasil Tekanan Darah.

Ketiga, pemeriksaan Oximeter SpO2 dan Detak Jantung menggunakan Klip Sensor 2, serta Suhu Tubuh menggunakan Klip Sensor 3. Caranya serupa: posisikan tangan pasien tenang di atas meja, jepitkan klip sensor yang sesuai, pilih tombol parameternya, lalu tekan OK Mulai Scan hingga pembacaan selesai.

Keempat, pengukuran Antropometri Berat Badan dan Tinggi Badan, yang bisa dilakukan nirkabel melalui Bluetooth maupun ketik manual. Untuk Berat Badan, pilih Baca dari BLE lalu persilakan pasien naik ke timbangan digital eufy T9120 hingga angka stabil dan terkunci otomatis. Sedangkan untuk Tinggi Badan, gunakan stadiometer ultrasonik Bluetooth bleScaleHeight yang dilengkapi layar OLED dan tiga tombol fisik. Sebelum digunakan pertama kali, kosongkan area di bawah sensor hingga lantai, lalu tahan Tombol dua Kalibrasi sampai layar OLED menampilkan Auto-Tare dan nol koma nol sentimeter—kalibrasi ini langsung tersimpan permanen. Saat memeriksa pasien, klik Tinggi Badan lalu Baca dari BLE di layar MEDISYN, minta pasien berdiri tegak di bawah sensor hingga layar OLED menunjukkan status STABIL, lalu tekan Tombol satu Ukur untuk mengunci dan mengirim angka tinggi badan ke MEDISYN. Setelah data masuk, cukup tekan Tombol tiga Reset agar alat siap mengukur pasien berikutnya.

**[Segmen 6 — Konfirmasi Hasil, BMI Otomatis & Cetak Struk Bluetooth]**
Seluruh hasil pemeriksaan akan tampil pada sembilan kartu berwarna lengkap dengan klasifikasi klinis otomatis, seperti Normal, Waspada, Hipoglikemia, Hipertensi, Bradikardia, hingga Demam, sesuai tabel nilai rujukan medis MEDISYN. Perhatikan pula ikon gembok di sidebar kiri. Selama sesi pemeriksaan masih berjalan, menu navigasi otomatis dikunci agar petugas tidak salah menekan halaman lain dan kehilangan data ukur.

Begitu Tinggi Badan dan Berat Badan terisi, sistem otomatis menghitung Indeks Massa Tubuh atau BMI lengkap dengan keterangannya—yang disesuaikan dengan jenis kelamin, kelompok umur, berat, dan tinggi badan pasien—dan menampilkannya tepat di kotak Detail Pasien di bawah kolom Email. Pada setiap kartu hasil, petugas dapat menekan Ulang bila ingin mengukur kembali, atau menekan Selesai lalu Ya, Sudah Sesuai untuk mengunci nilainya. Setelah seluruh parameter tuntas, buka kembali jendela Pilih Pengukuran dan tekan tombol merah Simpan dan Selesai Sesi. Data tersimpan ke database dan kunci sidebar otomatis terbuka. Terakhir, ketuk tombol Print Data untuk mencetak struk secara nirkabel melalui POS Printer 58 MP58, lengkap dengan Logo UDINUS, Logo MEDISYN, seluruh angka pemeriksaan, serta nilai dan keterangan BMI.

**[Segmen 7 — Data Pengukuran, Grafik Tren & Kirim API]**
Semua riwayat pemeriksaan dapat dikelola melalui menu Data Pengukuran. Di sini petugas dapat mencari pasien berdasarkan nama atau NIK, menyaring berdasarkan rentang waktu, mengubah biodata lewat tombol Edit, maupun mengunduh laporan ke format CSV—baik untuk satu pasien, beberapa pasien terpilih lewat Export Selected, maupun seluruh database lewat Export All. Apabila koper sudah terhubung ke internet melalui WiFi, klik tombol hijau Kirim Data, pilih Puskesmas tujuan, lalu konfirmasi untuk mengunggah rekam medis langsung ke server API Dinas Kesehatan.

Dengan mengetuk salah satu nama pasien, Anda akan masuk ke halaman Detail Riwayat. Seluruh kunjungan pasien tersaji dalam tabel rapi yang bisa digeser secara halus lengkap dengan kolom BMI dan keterangannya, disertai kurva grafik tren perkembangan kesehatan. Anda juga dapat memfilter kunjungan untuk satu hari tertentu atau rentang tanggal tertentu, lalu menekan tombol Print Data untuk mencetak ringkasan satu hari, rentang waktu, maupun per baris kunjungan—baik ke printer struk Bluetooth maupun sebagai laporan PDF browser yang sudah dilengkapi Logo UDINUS, Logo MEDISYN, serta keterangan BMI.

**[Segmen 8 — Khusus Admin: Tambah User, 4 Perangkat BLE, Kalibrasi & WiFi]**
Berikutnya adalah menu khusus Administrator. Pertama, menu Tambah User untuk membuat akun tersendiri bagi petugas pendaftaran dengan hak akses Operator yang khusus mengisi data pasien baru tanpa dapat mengubah setelan sistem.

Kedua, menu Pengaturan. Pada panel deteksi perangkat keras, pastikan ketiga kartu sensor I2C berwarna hijau. Bila kabel sensor baru dipasang setelah koper menyala, cukup tekan Cek Ulang dan Re-Init Bus I2C. Di sebelahnya tersedia kontrol penuh untuk keempat perangkat Bluetooth: klik Scan dan Hubungkan serta Test Print untuk POS Printer MP58; tahan tombol Bluetooth pada Omron hingga tampil kode strip-P-strip lalu klik Scan dan Pair Omron; dan untuk timbangan eufy T9120 maupun alat ukur tinggi bleScaleHeight, cukup aktifkan perangkatnya lalu tekan Scan dan Cek Koneksi, atau simpan alamat MAC baru apabila unit diganti.

Menggulir ke bawah, terdapat panel Kalibrasi Offset untuk menyesuaikan koreksi plus atau minus delapan parameter terhadap alat pembanding laboratorium tanpa perlu mengubah kode program, lengkap dengan tombol Auto-Kalibrasi Tensi dan BPM otomatis dari data Omron. Di halaman ini pula, Admin dapat menghubungkan koper ke jaringan WiFi melalui tombol Scan dan melihat IP Address aktif perangkat, serta mengatur alamat URL server tujuan pada panel Konfigurasi Endpoint API Dinas Kesehatan di bagian atas.

**[Segmen 9 — Khusus Admin: Evaluasi AI & Machine Learning]**
Menu khusus Admin terakhir untuk peningkatan akurasi adalah Evaluasi AI. Di bagian atas tampil indikator performa ilmiah pembacaan spektrometri Klip Sensor 1, meliputi persentase akurasi, MAE, R-kuadrat, dan RMSE, lengkap dengan tombol Cetak Laporan siap arsip. Seluruh data mentah sensor tersimpan otomatis sebagai dataset penelitian. Admin dapat melakukan fine-tuning model gelombang PPG terhadap data pembanding Omron, meninjau tabel data yang kini tertata rapi sepuluh baris per halaman dengan navigasi Prev satu dua tiga titik-titik Next tanpa perlu menggeser layar ke kanan, serta memasukkan nilai pembanding alat standar pada kolom Ground-Truth. Setelah terkumpul minimal delapan sampel berlabel Ground-Truth, cukup tekan tombol oranye Latih ML Gula, Kolesterol, atau Asam Urat untuk memperbarui model kecerdasan buatan langsung di dalam perangkat, atau unduh dataset mentahnya dalam format CSV dan JSON.

**[Segmen 10 — Logout, Troubleshooting, Shutdown Aman & Penutup]**
Apabila terjadi pergantian petugas jaga, cukup tekan menu Logout di bagian bawah sidebar untuk kembali ke halaman Login. Bila menemui kendala di lapangan, ingat beberapa langkah penanganan cepat berikut: jika pembacaan Klip Sensor 2 tidak stabil, pastikan klip tidak ditekan dari atas dan tangan rileks di meja; jika Klip Sensor 1 gagal mendeteksi jari, rapatkan bantalan jari pada jendela optik atau jalankan Cek Ulang Bus I2C di Pengaturan; jika data Omron belum masuk, pastikan tombol di layar MEDISYN diklik lebih dulu sebelum menekan START pada manset; jika printer belum mencetak, periksa daya baterai serta posisi sisi licin kertas termal; dan jika sidebar memunculkan ikon gembok, akhiri sesi dengan menekan Simpan dan Selesai Sesi atau Ganti Pasien Lain. Bagi teknisi dan peneliti, database mentah juga dapat diakses melalui Adminer di port 8080.

Setelah seluruh tugas pelayanan selesai, jalankan prosedur mematikan daya dua tahap: buka menu Shutdown, pilih tombol merah Matikan Alat, konfirmasi OK, tunggu hingga layar benar-benar gelap, barulah tekan Tombol Power Logam sampai lampu indikatornya padam. Lepas konektor ulir dengan rapi, simpan kembali ketiga klip sensor ke dalam laci depan, dan tutup koper.

Demikian panduan lengkap penggunaan Sistem Monitoring Kesehatan MEDISYN, Fakultas Teknologi Cerdas, Universitas Dian Nuswantoro. Terima kasih dan selamat bertugas.

---

## Bagian 3 — Opsi Pemecahan Menjadi 2 Video Terpisah

Jika ingin durasi video lebih singkat sesuai peran pengguna, naskah di atas dapat langsung dipecah menjadi dua episode:

| Episode | Judul Saran | Segmen yang Dipakai | Estimasi Durasi |
| :--- | :--- | :--- | :--- |
| **Video 1 (Operasional Harian / Kader)** | Cara Memasang, Mengukur Pasien, & Mencetak Struk di MEDISYN | Segmen 1, 2, 3, 4, 5, 6, 7, dan 10 | ± 8 – 9 menit |
| **Video 2 (Khusus Admin & Peneliti)** | Pengaturan Hardware BLE, Kalibrasi Offset, WiFi & Evaluasi AI MEDISYN | Pembukaan singkat + Segmen 8, 9, dan Penutup | ± 3 – 4 menit |
