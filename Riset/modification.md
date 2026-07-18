# 📝 Rencana Modifikasi Dokumen Proposal Forestcue (PKM-GFT 2026)

Dokumen ini berisi draf revisi lengkap untuk proposal **Forestcue** (PKM-GFT 2026). Draf ini dirancang untuk mengatasi kelemahan/celah pada dokumen proposal asli yang diidentifikasi dalam [kritisi_forestcue.md](file:///D:/KIM26/Riset/kritisi_forestcue.md) dengan menyertakan solusi ilmiah dari [referensi_riset_forestcue.md](file:///D:/KIM26/Riset/referensi_riset_forestcue.md).

---

## 📌 BAGIAN 1: PERUBAHAN KONSEP FUNDAMENTAL (PARADIGMA SISTEM)

Sebelum masuk ke revisi teks per bab, berikut adalah rangkuman perubahan paradigma teknologi pada Forestcue yang harus disesuaikan di seluruh bagian dokumen Google Doc:

| Aspek | Konsep Lama (Dalam Proposal Asli) | Konsep Baru (Hasil Riset & Revisi) | Justifikasi Ilmiah |
| :--- | :--- | :--- | :--- |
| **Arsitektur Drone** | Satu unit drone multifungsi untuk seluruh fase (Foresight, Forestigation, Forestoration). | **Swarm Drone (Armada Drone)** terspesialisasi yang dikoordinasikan oleh AI pusat. | Mengatasi batasan *payload* fisik. Satu drone tidak mungkin membawa sensor thermal, tangki cairan, peluncur pneumatik, dan *seeder* sekaligus (DJI Matrice + Agras T40 + Wild Hopper). |
| **Konektivitas** | Jaringan IoT real-time tanpa spesifikasi di hutan terpencil. | **Hybrid IoT Network**: Jaringan sensor tanah (mesh LoRaWAN) + *Satellite Backhaul* (Iridium SBD/Starlink). | Hutan Kalimantan/Papua tidak memiliki sinyal seluler (4G/5G). LoRaWAN terbukti berhasil di Bengkalis, Riau untuk pengiriman data nirkabel hemat energi. |
| **Deteksi Gambut** | Deteksi titik panas (*hotspot*) permukaan menggunakan kamera thermal drone. | **Multi-Sensor Fusion**: Kamera thermal drone + sensor gas CO/CO₂ di permukaan tanah (*ground level*). | Kebakaran gambut (*peat fire*) bersifat *smoldering* (tanpa api terbuka) di bawah tanah (kedalaman 0.5–2 m) dan tertutup kanopi hutan lebat. Gas CO meningkat 10–100x sebelum api permukaan muncul. |
| **Metode Pemadaman** | Peluncuran *Extinguisher Ball* secara pneumatik untuk kebakaran gambut. | Pemisahan metode: *Extinguisher Ball* & *Water-based Wetting Agent* (drone) untuk kebakaran permukaan; Koordinasi sistem *Water Injection* (darat) untuk kebakaran gambut. | Bola pemadam permukaan tidak efektif menembus lapisan gambut bawah tanah. Injeksi air bawah tanah butuh 3.81–4.22 L/kg gambut (Paper UI, 2022). Wetting agent ramah lingkungan meminimalkan ekotoksisitas retardant komersial (Schammel, 2024). |

---

## 📌 BAGIAN 2: DRAF REVISI BAB 1. PENDAHULUAN

### 🔍 1.1 Latar Belakang (Halaman 1)
*   **Teks Asli (Paragraf 5):**
    > "...Forestcue beroperasi melalui tiga fase utama, yaitu pencegahan (Foresight), penanggulangan (Forestigation), dan pemulihan ekosistem (Forestoration). Sistem ini memanfaatkan thermal camera, sensor IoT, GPS Mapping, GIS, dashboard monitoring, serta drone pemadam yang dilengkapi Extinguisher Ball..."
*   **Draf Revisi:**
    > "...Forestcue beroperasi melalui tiga fase utama yang terintegrasi: pencegahan (Foresight), penanggulangan (Forestigation), dan pemulihan ekosistem (Forestoration). Sistem ini memanfaatkan **armada drone terspesialisasi (*coordinated UAV swarm*)** yang bekerja sinergis dengan **jaringan sensor tanah (*ground IoT sensor network*) berbasis LoRaWAN** dan **transmisi satelit (*satellite backhaul*)**. Pada fase pemantauan, sistem menggabungkan pencitraan termal udara dengan sensor gas CO/CO₂ di permukaan tanah guna mengidentifikasi titik panas (*hotspot*) maupun kebakaran gambut bawah permukaan (*smoldering peat fire*) di bawah kanopi hutan yang rapat. Pada fase penanggulangan, armada drone pemadam menyemprotkan *water-based wetting agent* ramah lingkungan serta meluncurkan bola pemadam untuk kebakaran permukaan. Untuk kebakaran gambut sub-permukaan, sistem mengoordinasikan tim darat untuk melakukan pemadaman presisi menggunakan metode *subsurface water injection*. Terakhir, pada fase pemulihan, drone pembenih melakukan reboisasi presisi menggunakan kapsul benih berlapis nutrisi (*seed coating*). Seluruh data divisualisasikan pada *dashboard monitoring* real-time berbasis *data fusion*..."

### 🔍 1.2 Tujuan & 1.3 Manfaat (Halaman 2)
*   **Tujuan Poin 2 (Draf Revisi):**
    > "2. Mendukung pemulihan ekosistem pasca-kebakaran hutan secara presisi melalui teknologi *aerial seeding* menggunakan benih pioneer tropis yang dilengkapi lapisan pelindung nutrisi (*seed coating*)."
*   **Manfaat Poin 2 (Draf Revisi):**
    > "2. Mempercepat proses pemadaman kebakaran permukaan dan gambut secara terukur, meminimalkan paparan risiko langsung pada personel pemadam di lapangan, serta mempercepat rehabilitasi lahan kritis pasca-kebakaran."

---

## 📌 BAGIAN 3: DRAF REVISI BAB 2. GAGASAN

### 🔍 2.2 Tawaran Solusi (Halaman 5)

#### 📝 Sub-Bagian A: Arsitektur Ekosistem Forestcue (Revisi Swarm Drone & IoT)
*   **Teks Asli:**
    > "Sistem Forestcue menggunakan satu unit drone multifungsi yang bekerja melalui tiga tahapan utama, yaitu Foresight, Forestigation, dan Forestoration..."
*   **Draf Revisi:**
    > "Ekosistem Forestcue dirancang sebagai sistem terintegrasi yang menggabungkan **armada drone otonom terspesialisasi (*UAV Swarm*)** dan **jaringan sensor tanah nirkabel (*Wireless Ground Sensor Network*)**. Pendekatan ini mengatasi keterbatasan kapasitas angkut (*payload*) fisik pada satu drone tunggal. Komponen perangkat keras Forestcue terdiri atas:
    > 1. **UAV Surveillance (Fase Foresight):** Menggunakan wahana sekelas DJI Matrice 400 (kapasitas muat ~6 kg) yang dilengkapi kamera thermal radiometrik, kamera RGB *high-resolution*, dan modul pemetaan GPS/GIS.
    > 2. **UAV Extinguisher & Suppressant (Fase Forestigation):** Menggunakan drone kelas berat (*heavy-lift*) sekelas DJI Agras T40 atau *custom octocopter* (kapasitas muat 40–50 kg) yang membawa tangki berisi *water-based wetting agent* ramah lingkungan (untuk meminimalkan toksisitas logam berat dibanding retardant komersial) dan peluncur pneumatik bertekanan tinggi untuk meluncurkan *Extinguisher Ball*.
    > 3. **UAV Seeder (Fase Forestoration):** Menggunakan drone pembawa benih otonom (*Bio-Drone Seeder*) yang dilengkapi dispenser pneumatik untuk menjatuhkan kapsul benih (*seed pellet*).
    > 4. **Ground IoT Sensor Nodes:** Node sensor bertenaga surya yang ditanam di area prioritas karhutla, dilengkapi sensor suhu, kelembaban tanah gambut, dan sensor gas CO/CO₂. Node-node ini terhubung membentuk jaringan *LoRa-Mesh* dengan jangkauan 1–3 km per node. Data dari gateway LoRa lokal dikirim ke cloud pusat kendali menggunakan *satellite backhaul* (Iridium SBD atau Starlink) untuk mengatasi ketiadaan sinyal seluler di dalam hutan pedalaman."

#### 📝 Sub-Bagian B: Deteksi Dini & Prediksi Risiko (Fase Foresight)
*   **Teks Asli:**
    > "...Selain mendeteksi anomali suhu secara real-time, Forestcue memanfaatkan model Wildfire Risk Prediction berbasis machine learning yang mengintegrasikan data sensor IoT, data cuaca, histori kebakaran, dan data spasial untuk menghasilkan peta risiko kebakaran..."
*   **Draf Revisi:**
    > "Fase Foresight mengintegrasikan data spasial-temporal untuk mendeteksi dini karhutla melalui dua pendekatan utama:
    > 1. **Model Wildfire Risk Prediction (ML):** Menggunakan algoritma **Ensemble XGBoost dan Random Forest** untuk memetakan tingkat kerawanan wilayah. Model ini dilatih menggunakan dataset historis kebakaran hutan Indonesia (NASA FIRMS MODIS/VIIRS), data cuaca harian (BMKG), data topografi (SRTM/ALOS DEM), dan data tinggi muka air lahan gambut (BRGM). Hasil pengujian literatur menunjukkan model ensemble ini mencapai nilai *Area Under Curve* (AUC) > 0.85 dalam klasifikasi kerawanan.
    > 2. **Deteksi Sub-Kanopi & Lahan Gambut:** Karena tajuk hutan hujan tropis yang lebat memblokir tanda panas (*heat signature*), sistem memanfaatkan data dari *Ground IoT Sensor*. Sensor gas CO/CO₂ mendeteksi peningkatan konsentrasi karbon monoksida (hingga 10–100x lipat) yang dilepaskan oleh proses pembakaran tanpa nyala (*smoldering*) di dalam tanah gambut kering sebelum api muncul di permukaan. Jika anomali terdeteksi, gateway akan mengirimkan alert otomatis via satelit ke homebase."

#### 📝 Sub-Bagian C: Navigasi Otonom & Model Penyebaran Api (Fase Forestigation)
*   **Teks Asli:**
    > "...drone yang sama beralih ke tahap Forestigation dengan mengaktifkan teknologi AI-Based Navigation System untuk bergerak secara otonom menuju titik kebakaran dengan menentukan jalur optimal, sistem juga memanfaatkan model prediksi penyebaran api berbasis data cuaca, arah angin, kelembapan, dan topografi wilayah..."
*   **Draf Revisi:**
    > "Ketika alarm peringatan dini terpicu, UAV pemadam diluncurkan secara otomatis dari homebase terdekat. Navigasi otonom di bawah kanopi hutan yang lebat (lingkungan tanpa sinyal GPS atau *GPS-denied environment*) diselesaikan dengan mengimplementasikan teknologi **Sensor Fusion LiDAR-Visual-Inertial SLAM (*Simultaneous Localization and Mapping*)** berbasis arsitektur *Super Odometry*. Drone mendeteksi batang pepohonan sebagai penanda spasial (*semantic landmarks*) alami untuk menghindari rintangan secara real-time.
    > Untuk mengoptimalkan rute pemadaman swarm drone, Forestcue menggunakan **Model Prediksi Penyebaran Api Spasiotemporal (CNN-LSTM Hybrid)** yang disesuaikan dengan karakteristik hutan tropis basah dan lahan gambut Indonesia (menggantikan model Rothermel/FARSITE yang hanya cocok untuk hutan subtropis). Model ini memprediksi laju penyebaran api permukaan berdasarkan arah angin, kelembaban relatif udara, dan topografi mikro.
    > Pemadaman dilakukan secara selektif:
    > - **Kebakaran Permukaan:** Swarm drone meluncurkan *Extinguisher Ball* kering dan menyemprotkan cairan pembasah berbasis air (*wetting agent*) untuk memutus rantai reaksi kimia api.
    > - **Kebakaran Lahan Gambut:** Karena api gambut merambat di bawah permukaan tanah (kedalaman 0.5–2 meter), pemadaman udara tidaklah efektif. Forestcue mengirimkan koordinat lokasi hotspot presisi ke tim darat (Manggala Agni / Satgas Karhutla) untuk mengaktifkan sistem pemadaman injeksi air bawah tanah (*subsurface water injection*), yang terbukti secara ilmiah membutuhkan volume air lebih hemat (3.81–4.22 L/kg gambut) dan 2 kali lebih efisien dibanding penyemprotan permukaan."

#### 📝 Sub-Bagian D: Pemulihan Ekosistem Presisi (Fase Forestoration)
*   **Teks Asli:**
    > "...modul Bio-Drone Seeder AI untuk melakukan regenerasi kawasan hutan yang menyebarkan kapsul biodegradable berisi benih tanaman hutan hujan tropis. Pemilihan jenis benih dilakukan menggunakan model rekomendasi berbasis machine learning..."
*   **Draf Revisi:**
    > "Setelah area dinyatakan aman oleh UAV pemantau, fase Forestoration dimulai menggunakan *Bio-Drone Seeder*. Pemilihan lokasi dan jenis benih diatur secara presisi:
    > 1. **Estimasi Kondisi Tanah (ML):** Sebelum penyebaran benih, UAV melakukan pemindaian menggunakan sensor multispektoral. Data citra diolah menggunakan algoritma **Random Forest Regression** dengan mengekstrak indeks vegetasi seperti NDVI, SAVI, dan *Red-Edge* untuk memprediksi kadar Nitrogen (N), Fosfor (P), Kalium (K), serta kelembaban tanah pasca-kebakaran dengan tingkat akurasi ($R^2 > 0.80$).
    > 2. **Rekomendasi Spesies & Teknologi Benih:** Hasil analisis tanah menjadi input bagi ML untuk merekomendasikan penanaman jenis pohon lokal pioneer tropis (misalnya *Shorea* spp., Fabaceae pioneer) yang adaptif terhadap tanah pasca-kebakaran ber-pH asam. Benih disebarkan dalam bentuk kapsul pelet biodegradable (*seed ball*) yang dilapisi campuran kompos, lempung, nutrisi tambahan, dan agen antijamur (*seed coating*). Uji literatur menunjukkan *direct seeding* dengan modifikasi lapisan pelindung ini mampu meningkatkan tingkat keberhasilan germinasi di lahan pasca-kebakaran dari yang semula di bawah 10% menjadi 30–60%."

---

### 🔍 2.3 Pihak yang Terlibat (Halaman 7)
*   **Tambahan Institusi Kunci pada Poin 1 (Pemerintah):**
    > "...Badan Nasional Penanggulangan Bencana (BNPB) bertanggung jawab dalam koordinasi penanggulangan bencana, **Badan Restorasi Gambut dan Mangrove (BRGM)** menyediakan data hidrologi lahan gambut serta panduan restorasi ekosistem gambut, sedangkan **Kementerian Perhubungan (Kemenhub)** berperan dalam regulasi, perizinan kelaikan terbang UAV, serta penyediaan koridor udara aman bagi drone kargo militer/industri..."

---

### 🔍 2.4 Langkah Strategis & Regulasi Penerbangan (Halaman 8)
*   **Teks Asli (Langkah 3 - Implementasi Awal):**
    > "Sistem mulai diterapkan pada wilayah dengan tingkat risiko kebakaran tinggi dengan melibatkan pemerintah, lembaga terkait, dan masyarakat lokal..."
*   **Draf Revisi:**
    > "3. **Implementasi Awal, Uji Regulasi, dan Integrasi**
    > Fase ini difokuskan pada pengurusan izin terbang otonom (*Beyond Visual Line of Sight - BVLOS*) di bawah regulasi **Kementerian Perhubungan Indonesia (Permenhub PM 37/2020)** dan kepatuhan standar keselamatan sipil **CASR Part 107**. Sistem diuji coba pada area percontohan terbatas di lahan gambut Sumatera (Riau) atau Kalimantan Tengah dengan mendirikan stasiun pemantau nirkabel (LoRaWAN) dan menguji keandalan transmisi satelit saat kondisi udara tertutup asap pekat karhutla. Kolaborasi dengan BRGM dilakukan untuk menyelaraskan peta restorasi gambut nasional dengan rencana reboisasi udara (*aerial seeding*)."

---

## 📌 BAGIAN 4: DRAF REVISI BAB 3. KESIMPULAN

### 🔍 3.1 Gagasan yang Diajukan (Halaman 9)
*   **Draf Revisi:**
    > "Forestcue (Forest Rescue Ecosystem) merupakan ekosistem mitigasi karhutla tropis dan lahan gambut terintegrasi yang menyinergikan teknologi **Armada Drone Otonom Terspesialisasi (*Coordinated UAV Swarm*)** dan **Jaringan Sensor Tanah Nirkabel (*Wireless Ground Sensor Network*)** berbasis LoRa-Mesh serta transmisi satelit global. Ekosistem ini bekerja secara real-time dan prediktif melalui tiga fase berkelanjutan: Foresight (pemantauan titik panas udara berbasis thermal imaging dan deteksi kebakaran gambut sub-kanopi berbasis sensor CO/CO₂), Forestigation (penanggulangan cepat kebakaran permukaan menggunakan drone pemadam dengan cairan pembasah ramah lingkungan serta koordinasi sistem injeksi air darat untuk kebakaran gambut berbasis model CNN-LSTM), dan Forestoration (pemulihan ekosistem presisi pasca-kebakaran menggunakan pemetaan multispektoral tanah dan *Bio-Drone Seeder*)."

### 🔍 3.2 Cara Realisasi Gagasan & Estimasi Kelayakan Ekonomi (Halaman 10)
*   **Draf Revisi:**
    > "Realisasi Forestcue ditargetkan selesai dalam waktu 3–4 tahun melalui empat tahapan utama. Aspek kelayakan ekonomi dianalisis berdasarkan studi perbandingan biaya (*cost-benefit analysis*). Meskipun investasi awal pengembangan sistem AI, pembelian armada drone industrial (seperti kelas DJI Agras), dan penanaman node sensor LoRaWAN diestimasi membutuhkan biaya yang signifikan, nilai ini jauh lebih kecil jika dibandingkan dengan kerugian akibat karhutla Indonesia yang mencapai 16 membuat USD (Bank Dunia, 2015) serta emisi karbon yang merusak komitmen NDC Indonesia. Sistem ini menawarkan pemadaman dini yang mencegah kebakaran meluas ke skala tak terkendali, sehingga menghemat biaya operasi tanggap darurat nasional jangka panjang."

---

## 📌 BAGIAN 5: TAMBAHAN REFERENSI ILMIAH (DAFTAR PUSTAKA)

Tambahkan daftar pustaka ilmiah berikut untuk memperkuat validitas sains data, teknologi drone, dan mitigasi gambut pada proposal:

1.  **Andrianarivony, H. S., & Akhloufi, M. A.** (2024). Machine Learning and Deep Learning for Wildfire Spread Prediction: A Review. *Fire*, 7(12), 482. https://doi.org/10.3390/fire7120482
2.  **Liu, X., Jiao, J., & Zhang, J.** (2022). Large-Scale Autonomous Flight With Real-Time Semantic SLAM Under Dense Forest Canopy. *IEEE Robotics and Automation Letters*, 7(2), 5512–5519. https://doi.org/10.1109/LRA.2022.3154047
3.  **Rajan, A., et al.** (2026). Designing a drone-based system for optimized seed ball deployment in reforestation applications. *European Journal of Forest Engineering*, 12(1), 70–78.
4.  **Schammel, M. H., Gold, S. J., & McCurry, D. L.** (2024). Metals in Wildfire Suppressants. *Environmental Science & Technology Letters*, 11(3), 245-251. https://doi.org/10.1021/acs.estlett.4c00727
5.  **Shmuel, A., & Heifetz, E.** (2022). Global Wildfire Susceptibility Mapping Based on Machine Learning Models. *Forests*, 13(7), 1050. https://doi.org/10.3390/f13071050
6.  **University of Indonesia Research Team.** (2022). Experimental study on peat fire suppression through water injection in laboratory scale. *Alexandria Engineering Journal*, 61(12), 12525–12537. https://doi.org/10.1016/j.aej.2022.06.036
7.  **Zhao, S., et al.** (2021). Super Odometry: IMU-centric LiDAR-Visual-Inertial Estimator for Challenging Environments. *Proceedings of the IEEE International Conference on Robotics and Automation (ICRA)*, 5129-5136. https://doi.org/10.1109/ICRA48506.2021.9560824
