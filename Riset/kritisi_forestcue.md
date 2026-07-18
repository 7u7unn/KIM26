# 🔍 Kritisi & Kurasi Riset Lanjut — Proposal Forestcue (PKM-GFT 2026)

> **Dokumen ini merangkum kelemahan, ketidakjelasan, dan celah argumentasi** dalam setiap metode/gagasan yang diajukan di proposal Forestcue. Setiap item dirancang menjadi bahan riset lanjutan untuk diperkuat sebelum finalisasi.

---

## 🔴 A. TEKNOLOGI DRONE (Hardware & Kemampuan Fisik)

### A1. Klaim "Satu Unit Drone Multifungsi" — Terlalu Ambisius
- **Masalah:** Proposal mengklaim satu unit drone menjalankan 3 fase (Foresight, Forestigation, Forestoration) secara bergantian. Secara teknis, ini berarti satu drone harus membawa: thermal camera, sensor IoT, GPS, tangki cairan pemadam, tabung pneumatik bertekanan tinggi, dan *bio-seeder* — semua sekaligus.
- **Celah:** Tidak ada penjelasan soal **kapasitas muatan (payload capacity)** drone. Kombinasi semua perangkat tersebut sangat berat dan mustahil diangkut oleh satu drone sipil komersial.
- **Bahan Riset:** Cari drone kelas industrial (misal DJI Agras, Matrice series) dan spesifikasi payload-nya. Pertimbangkan apakah realistis menggunakan 1 drone atau perlu armada drone terpisah per fungsi.

### A2. Extinguisher Ball + High-Pressure Pneumatic — Belum Ada Validasi Skala Hutan
- **Masalah:** Sistem peluncuran *Extinguisher Ball* menggunakan tekanan pneumatik untuk "menjangkau celah-celah lahan gambut."
- **Celah:** Tidak dijelaskan: jarak jangkau efektif, ukuran bola pemadam, jumlah bola yang bisa dibawa per penerbangan, dan luas area yang bisa dipadamkan per bola. Juga tidak ada data bahwa *Extinguisher Ball* efektif untuk kebakaran lahan gambut yang terbakar dari bawah permukaan (bukan dari atas).
- **Bahan Riset:** Cari literatur efektivitas *Extinguisher Ball* untuk *peat fire* (gambut). Bandingkan dengan metode pemadaman gambut yang sudah terbukti (water injection, dll.).

### A3. Liquid Fire Suppressant Tank — Referensi Material Belum Ada
- **Masalah:** Pada fase Foresight, drone disebut menyemprotkan "cairan pemadam ramah lingkungan."
- **Celah:** Tidak disebutkan jenis cairan apa, volume tangki, radius semprotan, dan apakah cairan ini aman bagi flora/fauna hutan hujan tropis jika disemprotkan preventif.
- **Bahan Riset:** Riset fire suppressant ramah lingkungan (mis. *Phos-Chek*, *Barricade Gel*, atau formula berbasis air) yang telah tersertifikasi dan tidak merusak ekosistem.

### A4. Bio-Drone Seeder — Klaim Presisi Tanpa Dasar Metodologis
- **Masalah:** Drone disebut menyebar "kapsul biodegradable berisi benih" dengan pemilihan jenis benih menggunakan ML.
- **Celah:** Tidak dijelaskan: kecepatan tumbuh benih di tanah pasca-kebakaran (yang biasanya asam dan miskin nutrisi), tingkat keberhasilan germinasi (*germination rate*), apakah cukup sekadar dijatuhkan dari udara (tanpa kontak tanah yang baik), dan siapa yang memantau keberhasilannya.
- **Bahan Riset:** Cari studi tentang *aerial seeding* pasca kebakaran hutan (sudah banyak dilakukan di Australia dan California). Cari data tingkat keberhasilan dan species apa yang cocok untuk hutan tropis Kalimantan/Sumatera pasca-karhutla.

---

## 🔴 B. SISTEM AI & MACHINE LEARNING

### B1. Wildfire Risk Prediction Model — Tidak Ada Arsitektur & Dataset
- **Masalah:** Disebutkan "model *Wildfire Risk Prediction* berbasis machine learning yang mengintegrasikan data sensor IoT, data cuaca, histori kebakaran, dan data spasial."
- **Celah:** Tidak disebutkan: algoritma apa yang digunakan (Random Forest? CNN? LSTM?), dataset apa yang dipakai untuk training, akurasi model, dan bagaimana model divalidasi di kondisi Indonesia (bukan model dari dataset luar negeri).
- **Bahan Riset:** Cari dataset kebakaran hutan Indonesia (LAPAN/SiPongi/KLHK). Cari paper tentang wildfire prediction ML yang menggunakan data Asia Tenggara. Pertimbangkan arsitektur model yang cocok untuk data spasial-temporal.

### B2. AI-Based Navigation System — Tidak Ada Spesifikasi Teknis
- **Masalah:** Drone diklaim bergerak "secara otonom menuju titik kebakaran dengan menentukan jalur optimal."
- **Celah:** Navigasi otonom di hutan sangat kompleks — ada tantangan sinyal GPS di bawah kanopi hutan lebat, obstacle avoidance di antara pepohonan, dan komunikasi *real-time* dengan homebase ketika berada jauh di dalam hutan. Tidak ada penjelasan bagaimana tantangan ini diatasi.
- **Bahan Riset:** Cari literatur tentang autonomous UAV navigation in dense forest/GPS-denied environments. Teknologi alternatif: SLAM (Simultaneous Localization and Mapping), LiDAR-based navigation.

### B3. Prediksi Penyebaran Api — Asumsi Data Terlalu Optimistik
- **Masalah:** Disebutkan sistem memprediksi penyebaran api "berbasis data cuaca, arah angin, kelembapan, dan topografi."
- **Celah:** Model penyebaran api (fire spread model) seperti Rothermel atau FARSITE membutuhkan data yang sangat granular dan *real-time*. Tidak dijelaskan bagaimana data topografi dan cuaca resolusi tinggi diperoleh untuk kawasan hutan terpencil di Kalimantan yang belum memiliki infrastruktur sensor memadai.
- **Bahan Riset:** Cari paper tentang *fire spread modeling* di kawasan tropis. Pelajari model FARSITE, BehavePlus, atau model spesifik Asia Tenggara. Identifikasi gap ketersediaan data topografi resolusi tinggi Indonesia.

### B4. Model Rekomendasi Benih (ML) — Validitas Data Training Dipertanyakan
- **Masalah:** ML digunakan untuk merekomendasikan jenis benih berdasarkan "kondisi tanah, kelembapan, tingkat kerusakan vegetasi, dan karakteristik ekosistem lokal."
- **Celah:** Dari mana data tanah diperoleh secara *real-time*? Drone tidak dijelaskan memiliki sensor kimia tanah. Apakah hanya dari citra visual drone? Jika iya, akurasinya sangat dipertanyakan untuk analisis kondisi tanah.
- **Bahan Riset:** Riset kemampuan multispectral/hyperspectral drone imaging untuk estimasi kondisi tanah pasca-kebakaran. Cari apakah ada sensor tanah portabel yang bisa dipasang di drone.

---

## 🟡 C. SISTEM IoT & INFRASTRUKTUR DATA

### C1. Jaringan Sensor IoT di Hutan Terpencil — Masalah Konektivitas
- **Masalah:** Sistem bergantung pada "jaringan IoT" untuk menghubungkan seluruh drone dengan pusat kendali secara *real-time*.
- **Celah:** Wilayah hutan terpencil (deep forest) di Kalimantan dan Papua tidak memiliki jaringan seluler (4G/5G). Tidak dijelaskan infrastruktur komunikasi apa yang digunakan — apakah LoRaWAN, satellite link (Starlink), atau mesh network antar-drone.
- **Bahan Riset:** Cari solusi komunikasi IoT untuk remote forest environment. Bandingkan LoRaWAN, Sigfox, NB-IoT, dan satellite-based IoT (Iridium, Orbcomm, Starlink). Pertimbangkan latensi dan biaya.

### C2. Thermal Camera — Batasan Deteksi di Kanopi Hutan Lebat
- **Masalah:** Thermal camera diklaim mampu mendeteksi titik panas secara *real-time*.
- **Celah:** Efektivitas thermal imaging dari drone sangat berkurang jika di bawah kanopi hutan hujan tropis yang rapat. Sumber panas di bawah lapisan kanopi mungkin tidak terdeteksi hingga api sudah membesar dan keluar dari kanopi. Proposal tidak menyinggung keterbatasan ini sama sekali.
- **Bahan Riset:** Cari literatur tentang limitasi thermal UAV untuk forest fire detection di bawah dense canopy. Cari solusi alternatif: sensor gas (CO/CO2), satellite hotspot detection (MODIS, VIIRS) sebagai pelengkap.

### C3. Dashboard Monitoring — Tidak Ada Detail Arsitektur Sistem
- **Masalah:** Dashboard monitoring disebutkan berulang kali namun tidak dijelaskan secara teknis.
- **Celah:** Tidak ada penjelasan: siapa penggunanya (Satgas Karhutla? BNPB?), apakah berbasis web/mobile, bagaimana sistem alert/notifikasi bekerja, dan bagaimana data dari ratusan sensor dikelola (*data pipeline*).
- **Bahan Riset:** Pelajari arsitektur sistem dashboard disaster management yang sudah ada (mis. InaRisk milik BNPB). Identifikasi keunggulan Forestcue dibanding sistem yang sudah exist.

---

## 🟡 D. ASPEK EKONOMI & KEBERLANJUTAN

### D1. Tidak Ada Estimasi Biaya
- **Masalah:** Proposal tidak menyinggung sama sekali estimasi biaya pengembangan dan operasional Forestcue.
- **Celah:** Untuk gagasan GFT, reviewer akan mempertanyakan kelayakan finansial. Drone kelas industrial, sistem AI, infrastruktur IoT di hutan membutuhkan investasi sangat besar. Tanpa gambaran biaya, gagasan terasa "mengawang."
- **Bahan Riset:** Cari harga drone industri multifungsi, biaya pengembangan sistem AI, dan estimasi biaya pemasangan sensor IoT per km² hutan. Bandingkan dengan kerugian akibat karhutla (sudah ada angka Rp di proposal) untuk membangun argumen cost-benefit.

### D2. Model Bisnis & Sumber Pendanaan Tidak Jelas
- **Masalah:** Pihak yang terlibat disebutkan "Investor dan Perusahaan Teknologi" namun tidak ada model bisnis atau mekanisme pendanaan yang jelas.
- **Celah:** Apakah Forestcue akan menjadi milik pemerintah? Startup? Lisensi teknologi? Siapa yang menanggung biaya operasional rutin (baterai, perawatan drone, server AI)?
- **Bahan Riset:** Cari model bisnis teknologi mitigasi bencana yang sudah berhasil. Contoh: bagaimana Rain Bird, Planet Labs, atau startup agritech mendanai operasinya di negara berkembang.

---

## 🟡 E. ASPEK REGULASI & IMPLEMENTASI

### E1. Regulasi Drone di Kawasan Hutan Indonesia
- **Masalah:** Tidak ada pembahasan sama sekali tentang regulasi penerbangan drone di Indonesia.
- **Celah:** Penerbangan drone di atas kawasan hutan diatur oleh Kemenhub (Permenhub PM 37/2020) dan ada batasan ketinggian, area terbatas (restricted zone), dan keharusan izin khusus untuk drone di atas 25 kg. Ini adalah hambatan nyata yang harus diakui.
- **Bahan Riset:** Pelajari regulasi CASR Part 107 Indonesia dan Permenhub tentang UAS. Identifikasi langkah yang diperlukan untuk mendapatkan izin operasi drone di kawasan hutan lindung.

### E2. Interoperabilitas dengan Sistem yang Sudah Ada
- **Masalah:** Proposal tidak menyebut sama sekali sistem mitigasi Karhutla yang saat ini sudah berjalan (SiPongi+, LANCANG KUNING, dsb).
- **Celah:** Klaim keunggulan "terintegrasi" menjadi lemah tanpa perbandingan eksplisit dengan sistem yang sudah ada. Reviewer akan bertanya: "Kenapa tidak meningkatkan sistem yang ada saja?"
- **Bahan Riset:** Pelajari SiPongi+ (KLHK), sistem LAPAN, dan proyek sejenis. Posisikan Forestcue sebagai *complement* atau *upgrade* dari sistem yang sudah ada, bukan seolah-olah tidak ada sistem sebelumnya.

### E3. Skalabilitas — Berapa Drone yang Dibutuhkan per Wilayah?
- **Masalah:** Proposal hanya menyebut "homebase akan mengirimkan beberapa drone tambahan jika kebakaran meluas," namun tidak ada kalkulasi.
- **Celah:** Hutan Kalimantan luasnya ~540.000 km². Berapa homebase dan berapa drone yang dibutuhkan untuk coverage minimal? Ini penting untuk menunjukkan gagasan bisa dioperasionalisasikan secara realistis.
- **Bahan Riset:** Cari studi tentang optimal UAV deployment untuk forest surveillance. Hitung radius operasional drone (berdasarkan baterai/range) vs. luas area prioritas Karhutla.

---

## 🟢 F. ASPEK RISET & KEBARUAN ILMIAH

### F1. Tidak Ada Analisis *State of the Art*
- **Masalah:** Tidak ada bagian yang secara eksplisit membandingkan Forestcue dengan sistem sejenis yang sudah ada di dunia.
- **Celah:** Sudah ada banyak proyek drone untuk *wildfire* (mis. AerialX, Aerial Forest Fire UAV dari EU, FireDrone dari ETH Zürich). Tanpa positioning yang jelas, kebaruan Forestcue dipertanyakan.
- **Bahan Riset:** Lakukan *literature review* sistematis tentang AI+drone untuk wildfire. Identifikasi apa yang belum ada di sistem lain namun ada di Forestcue (mis. fase Forestoration/reboisasi otomatis mungkin menjadi pembeda yang sangat kuat).

### F2. Referensi Teknologi Drone Terlalu Sedikit
- **Masalah:** Dari 20 referensi, hanya sekitar 3-4 yang membahas teknologi drone/AI. Sisanya tentang dampak kebakaran hutan.
- **Celah:** Proporsi referensi tidak seimbang antara *problem framing* (dampak karhutla) vs. *solution validation* (bukti teknologi yang diajukan). Bagian solusi tampak kurang diperkuat secara ilmiah.
- **Bahan Riset:** Tambahkan minimal 5-8 referensi khusus tentang: autonomous drone systems, fire-fighting UAV, aerial seeding technology, dan wildfire ML prediction.

---

## 📌 RINGKASAN PRIORITAS RISET LANJUT

| Prioritas | Item | Alasan |
|-----------|------|--------|
| 🔴 Kritis | A1 — Payload drone satu unit multifungsi | Fondasi teknis gagasan bisa runtuh |
| 🔴 Kritis | A2 — Efektivitas Extinguisher Ball untuk gambut | Gambut ≠ kebakaran permukaan biasa |
| 🔴 Kritis | B1 — Arsitektur & dataset ML Wildfire Prediction | Klaim AI tanpa detail = lemah di mata reviewer |
| 🔴 Kritis | B2 — Navigasi otonom drone di hutan lebat | GPS denied environment = masalah nyata |
| 🟡 Penting | C1 — Komunikasi IoT di remote forest | Tanpa koneksi, semua real-time claim gugur |
| 🟡 Penting | C2 — Limitasi thermal camera di bawah kanopi | Jujur soal keterbatasan justru memperkuat kredibilitas |
| 🟡 Penting | D1 — Estimasi biaya & analisis cost-benefit | Menunjukkan gagasan bisa direalisasi |
| 🟡 Penting | E2 — Perbandingan dengan SiPongi+/sistem existing | Membuktikan kebaruan/novelty Forestcue |
| 🟢 Tambahan | F1 — State of the art & gap analysis | Memperkuat posisi ilmiah proposal |
| 🟢 Tambahan | A4 — Data sukses aerial seeding pasca karhutla | Memperkuat Forestoration sebagai pembeda |
