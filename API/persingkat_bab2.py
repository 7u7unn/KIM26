#!/usr/bin/env python3
"""
PERSINGKAT BAB 2 — Maksimal 1-2 paragraf per subbab.
Update Daftar Pustaka sesuai referensi yang dipakai.

Strategi:
- Untuk setiap subbab (2.1, 2.2, 2.2.1–2.2.5, 2.3, 2.4):
  hapus semua paragraf NORMAL_TEXT lama (kecuali gambar/heading),
  lalu insert teks baru yang dipersingkat.
- Proses dari indeks TERBESAR ke TERKECIL agar posisi tidak bergeser.
- Akhir: update Daftar Pustaka hanya dengan referensi yang masih terpakai.
"""

from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents"]
)
svc = build("docs", "v1", credentials=docs_creds)

doc = svc.documents().get(documentId=DOC_ID).execute()
body = doc.get("body", {}).get("content", [])

# ============================================================
# Kumpulkan semua paragraf dengan indeks
# ============================================================
all_paras = []
for i, elem in enumerate(body):
    if "paragraph" in elem:
        para = elem["paragraph"]
        style = para.get("paragraphStyle", {}).get("namedStyleType", "?")
        full_text = "".join(
            e.get("textRun", {}).get("content", "")
            for e in para.get("elements", [])
            if "textRun" in e
        )
        si = elem.get("startIndex")
        ei = elem.get("endIndex")
        all_paras.append({"idx": i, "si": si, "ei": ei, "style": style, "text": full_text.strip()})

def find_para_containing(keyword):
    for p in all_paras:
        if keyword in p["text"]:
            return p
    return None

def find_paras_in_range(idx_start, idx_end, style_filter=None):
    result = []
    for p in all_paras:
        if p["idx"] >= idx_start and p["idx"] < idx_end:
            if style_filter is None or p["style"] == style_filter:
                result.append(p)
    return result

# ============================================================
# KONTEN BAB 2 YANG DIPERSINGKAT
# ============================================================

# 2.1 Pemicu Gagasan → 2 paragraf ringkas
TEXT_21 = (
    "Kebakaran hutan dan lahan (karhutla) merupakan bencana yang berulang setiap tahun di Indonesia, "
    "terutama pada musim kemarau, dan menimbulkan kerugian ekologis, ekonomi, serta kesehatan yang masif "
    "(Cahyono dkk., 2015; Pinem dkk., 2022). Meningkatnya kejadian karhutla dipicu oleh kombinasi aktivitas "
    "manusia dan perubahan iklim global, dengan kebakaran gambut menyumbang emisi karbon masif yang memperparah "
    "krisis iklim (Ainurrohmah & Sudarti, 2022; Harrison dkk., 2009; Page dkk., 2002). Secara global, hampir "
    "6 juta hektare tutupan pohon hilang setiap tahun akibat kebakaran, dan tahun 2023 menjadi tahun terburuk "
    "dengan 12 juta hektare terbakar (World Resources Institute Indonesia, 2024). Di Indonesia, paparan asap "
    "menyebabkan 919.516 kasus ISPA di enam provinsi pada 2019, sementara kerugian ekonomi krisis kabut asap "
    "2015 diperkirakan mencapai 16 miliar USD (Pasai, 2020)."
)
TEXT_21_P2 = (
    "Berbagai upaya mitigasi yang ada masih bersifat parsial, hanya berfokus pada satu tahapan yaitu pemantauan, "
    "deteksi dini, atau pemadaman, tanpa integrasi dari pencegahan hingga pemulihan ekosistem "
    "(Syaufina, 2021; Amri dkk., 2024). Padahal, data suhu, kelembapan, hotspot, kondisi vegetasi, dan informasi "
    "spasial memiliki potensi besar untuk mendukung pengambilan keputusan secara cepat dan akurat. Oleh karena itu, "
    "diperlukan sistem terintegrasi berbasis AI dan IoT yang mampu beroperasi secara responsif, adaptif, dan "
    "berkelanjutan dari hulu ke hilir (Firmansyah dkk., 2024; Widiatmoko dkk., 2022)."
)

# 2.2 Tawaran Solusi (pengantar) → 1 paragraf
TEXT_22_INTRO = (
    "Forestcue (Forest Rescue Ecosystem) dikembangkan sebagai sistem mitigasi terintegrasi yang menggabungkan "
    "Artificial Intelligence (AI), Internet of Things (IoT), GIS, dan teknologi drone dalam satu ekosistem terpadu "
    "yang beroperasi melalui tiga fase: pencegahan (Foresight), penanggulangan (Forestigation), dan pemulihan "
    "ekosistem (Forestoration). Seluruh proses berbasis pengumpulan, pengolahan, dan pemanfaatan data secara "
    "real-time untuk mendukung pengambilan keputusan berbasis data (data-driven decision making)."
)

# 2.2.1 Arsitektur Sistem → 2 paragraf
TEXT_221 = (
    "Ekosistem Forestcue mensinergikan dua unit drone kustom terspesialisasi dan jaringan sensor tanah nirkabel. "
    "Drone VIGIL (Vigilance Intelligence Aerial Unit) berperan sebagai satuan udara pemantau yang dilengkapi kamera "
    "thermal radiometrik (LWIR), kamera RGB visual, sensor RGB-D/LiDAR, dan unit edge computing untuk inferensi "
    "model AI secara real-time; bertugas melakukan patroli otonom dan mendeteksi anomali kebakaran secara proaktif. "
    "Drone BLAZE (Broad-area Logistics for Active Zone Extinguishment) berperan sebagai eksekutor respons lapangan "
    "berupa hexacopter kelas berat dengan sistem mounting detachable untuk dua modul: (a) Modul Pemadaman "
    "membawa tangki water-based wetting agent dan mekanisme pelepasan fire-extinguishing ball MAP; serta "
    "(b) Modul Seeder membawa kapsul benih biodegradable untuk fase Forestoration."
)
TEXT_221_P2 = (
    "Jaringan Sensor Tanah (Ground IoT Sensor Network) melengkapi dua wahana udara dengan node sensor "
    "self-sustainable yang dipasang di area prioritas karhutla untuk deteksi dini kebakaran gambut bawah "
    "permukaan yang tidak dapat dijangkau kamera termal drone. Ketiga komponen ini dikendalikan secara terpadu "
    "oleh Ground Control System (GCS) yang memproses seluruh data fusion secara real-time (Liu dkk., 2022; "
    "Zhao dkk., 2021)."
)

# 2.2.2 Fase Foresight → 2 paragraf
TEXT_222 = (
    "Pada fase Foresight, VIGIL melakukan patroli udara berkelanjutan menggunakan pemetaan GIS, kamera thermal "
    "radiometrik, kamera RGB, dan sensor RGB-D/LiDAR untuk mendeteksi anomali suhu secara proaktif. GCS "
    "menjalankan dua subsistem AI secara paralel: (1) Peta Risiko Kebakaran berbasis Ensemble XGBoost dan Random "
    "Forest yang menghasilkan peta kerawanan harian berdasarkan data FIRMS, BMKG, BRGM, dan Sentinel-2 "
    "(Shmuel & Heifetz, 2022); serta (2) Deteksi Titik Api Real-Time menggunakan arsitektur Dual-Stream YOLOv8 "
    "yang memproses citra thermal-RGB secara simultan dengan latensi inferensi <50 ms untuk mendeteksi spot fire "
    "dan bumbungan asap secara real-time (Ramadan dkk., 2024; Li dkk., 2021)."
)
TEXT_222_P2 = (
    "Ketika anomali terdeteksi baik dari VIGIL maupun node sensor CO/CO₂ tanah, GCS secara otomatis mengirimkan "
    "peringatan dini kepada Satgas Karhutla dan meluncurkan protokol respons BLAZE. Prediksi spatio-temporal "
    "penyebaran api juga dijalankan menggunakan model hybrid Cellular Automata + ConvLSTM yang menghasilkan peta "
    "probabilistik penyebaran api untuk horizon t+1, t+3, dan t+6 jam ke depan, guna memandu jalur terbang "
    "BLAZE dan alokasi tim darat secara proaktif (Andrianarivony & Akhloufi, 2024)."
)

# 2.2.3 Fase Forestigation → 2 paragraf
TEXT_223 = (
    "Fase Forestigation mengadopsi strategi pemadaman dua tahap berdasarkan karakteristik kebakaran gambut yang "
    "memiliki api permukaan (surface fire) dan api membara bawah tanah (subsurface smoldering). Pada Tahap "
    "Pertama (Surface Suppression), BLAZE menjatuhkan fire-extinguishing ball berbahan Mono-Ammonium Phosphate "
    "(MAP) untuk memadamkan api vegetasi permukaan pada fase spot fire, dengan setiap bola MAP 0,5 kg efektif "
    "mencakup radius ~1 meter (Aydin dkk., 2019). MAP dipilih karena profil keamanan kimianya dibanding aerial "
    "retardants konvensional yang mengandung logam berat beracun (Schammel dkk., 2024). BLAZE juga dilengkapi "
    "sistem penyemprotan water-based wetting agent untuk meresap ke serasah gambut dan menekan laju penyebaran api."
)
TEXT_223_P2 = (
    "Pada Tahap Kedua (Subsurface Intervention), GCS mentransmisikan koordinat presisi lokasi smoldering "
    "(terdeteksi dari sensor CO/CO₂ tanah dan thermal VIGIL) kepada Satgas Karhutla untuk melakukan water "
    "injection langsung ke lapisan gambut menggunakan nosel bertekanan khusus. Metode ini terbukti memangkas "
    "waktu pemadaman hingga 50% dan lebih hemat air dibanding penyemprotan permukaan biasa "
    "(Mulyasih dkk., 2022). Jika kebakaran meluas, GCS mengirimkan armada BLAZE tambahan yang bekerja "
    "kolaboratif (coordinated UAV swarm) untuk memastikan cakupan pemadaman menyeluruh "
    "(Garcia dkk., 2022; Umar dkk., 2023)."
)

# 2.2.4 Fase Forestoration → 2 paragraf
TEXT_224 = (
    "Setelah kebakaran dipadamkan, BLAZE memasuki fase Forestoration dengan mengganti Modul Pemadaman menjadi "
    "Modul Seeder melalui sistem detachable mounting. VIGIL terlebih dahulu melakukan pemindaian multispektral "
    "pada lahan terdampak: (A) Estimasi Kondisi Tanah menggunakan Random Forest Regression berbasis indeks NDVI, "
    "SAVI, Red-Edge untuk memprediksi kadar N, P, K, dan kelembaban tanah (R² > 0,80) (Enriquez dkk., 2025); "
    "dilanjutkan (B) Rekomendasi Spesies Benih menggunakan Random Forest Classifier + MCDM AHP-TOPSIS untuk "
    "menentukan spesies lokal pioneer tropis yang paling sesuai per plot lahan berdasarkan kondisi ekologis "
    "dan kriteria kehutanan dari panduan restorasi BRGM (Rajan dkk., 2026)."
)
TEXT_224_P2 = (
    "BLAZE menyebarkan benih dalam bentuk kapsul seed ball biodegradable yang dilapisi kompos, lempung, nutrisi, "
    "dan agen antijamur untuk meningkatkan germination rate dari <10% menjadi 30–60% pada spesies pioneer tropis "
    "(Rajan dkk., 2026; Shteto dkk., 2025). Timing optimal penyebaran adalah 2–4 minggu setelah hujan pertama "
    "pasca-kebakaran, dan VIGIL kemudian melakukan monitoring NDVI berkala untuk mengevaluasi keberhasilan "
    "revegetasi (Triasto, 2019)."
)

# 2.2.5 Platform Data dan Dashboard → 2 paragraf
TEXT_225 = (
    "Forestcue memanfaatkan arsitektur data berlapis yang menghubungkan VIGIL, BLAZE, dan Ground Sensor Network "
    "dengan GCS secara real-time. Node sensor IoT di lapangan dilengkapi sensor CO/CO₂, suhu-kelembaban gambut, "
    "dan modul LoRaWAN dengan topologi LoRa Chain Relay (jangkauan 1–15 km per hop, packet reception rate >90%) "
    "(Michalczuk dkk., 2022). Untuk daya mandiri, setiap node menggunakan Hybrid Batteryless Energy Harvesting "
    "yang menggabungkan Thermoelectric Generator (TEG) berbasis efek Seebeck (ΔT = 3–8°C, umur teknis >15 tahun) "
    "(Braz dkk., 2021) dengan sel surya DSSC sub-kanopi dan superkapasitor, menghasilkan sistem batteryless yang "
    "beroperasi >10–15 tahun tanpa perawatan (Delgado dkk., 2020)."
)
TEXT_225_P2 = (
    "GCS mengintegrasikan pipeline data fusion dari tujuh sumber (FIRMS, Sentinel-2, BMKG, BRGM SIPALAGA, citra "
    "VIGIL, sensor tanah, dan data multispektral UAV) dan menjalankan empat subsistem AI secara terpadu: peta "
    "risiko harian (XGBoost + Random Forest), prediksi penyebaran api t+1/t+3/t+6 jam (Cellular Automata + "
    "ConvLSTM), deteksi titik api real-time (Dual-Stream YOLOv8 dengan latensi <50 ms), dan rekomendasi benih "
    "per plot (Random Forest + AHP-TOPSIS). Dashboard terintegrasi dengan SiPongi+ (KLHK) dan data groundwater "
    "level BRGM (SIPALAGA) untuk mengisi gap monitoring yang ada, serta menampilkan jalur terbang dan status "
    "misi VIGIL dan BLAZE secara real-time kepada operator."
)

# 2.3 Pihak yang Terlibat → 2 paragraf
TEXT_23 = (
    "Implementasi Forestcue memerlukan kolaborasi berbagai pihak agar sistem dapat berjalan efektif dan "
    "berkelanjutan. Pemerintah berperan melalui KLHK yang menyediakan data kawasan hutan, BNPB untuk koordinasi "
    "penanggulangan bencana, BMKG untuk data cuaca, BRGM untuk data hidrologi gambut dan panduan restorasi, "
    "Kemenhub untuk regulasi izin terbang otonom BVLOS sesuai Permenhub PM 37/2020 dan CASR Part 107, serta BRIN "
    "untuk riset dan pengembangan teknologi. Satgas Karhutla berperan sebagai pelaksana operasional yang "
    "memanfaatkan dashboard monitoring real-time, peta risiko, dan prediksi penyebaran api sebagai dasar "
    "pengambilan keputusan yang lebih cepat dan akurat."
)
TEXT_23_P2 = (
    "Akademisi dari perguruan tinggi, para ahli kehutanan, lingkungan, IoT, AI, dan robotika berkontribusi dalam "
    "perancangan drone, pengembangan sistem, dan penelitian inovasi mitigasi kebakaran. Investor dan perusahaan "
    "teknologi menyediakan dukungan finansial serta perangkat keras-lunak untuk pengembangan berkelanjutan. "
    "Masyarakat lokal berperan penting melalui pengetahuan lingkungan setempat untuk pemantauan kawasan, "
    "pelaporan dini potensi kebakaran, serta dapat diberdayakan sebagai operator drone dan tim pemulihan ekosistem "
    "pasca-kebakaran."
)

# 2.4 Langkah Strategis → 2 paragraf
TEXT_24 = (
    "Implementasi Forestcue dilakukan dalam lima tahapan strategis. (1) Riset dan Perencanaan (6–12 bulan): "
    "penelitian pola karhutla menggunakan data KLHK, BNPB, dan BMKG untuk memetakan wilayah rawan dan merancang "
    "spesifikasi teknis sistem. (2) Pengembangan dan Uji Coba (12–18 bulan): pengembangan perangkat keras-lunak "
    "termasuk drone, AI, dan sistem pendukung, serta uji coba di laboratorium dan lapangan pada wilayah risiko "
    "tinggi. (3) Implementasi Awal: penerapan pada wilayah percontohan gambut prioritas dengan mendirikan "
    "jaringan sensor LoRa Chain Relay, mengurus izin BVLOS, dan berkoordinasi dengan BRGM untuk menyelaraskan "
    "peta restorasi gambut nasional."
)
TEXT_24_P2 = (
    "(4) Evaluasi dan Optimalisasi: penilaian efektivitas sistem melalui perbandingan before–after terhadap "
    "baseline historis luas area terbakar dari SiPongi pada wilayah pilot yang sama, dilengkapi uji signifikansi "
    "statistik. KPI yang dipantau meliputi waktu deteksi ke alert, waktu alert ke pemadaman, luas area terbakar "
    "per kejadian, dan tingkat keberhasilan revegetasi (survival rate) dari plot yang di-seeding. "
    "(5) Ekspansi dan Keberlanjutan: setelah sistem terbukti efektif, implementasi diperluas ke wilayah rawan "
    "lainnya disertai program edukasi dan pelatihan masyarakat serta kolaborasi jangka panjang dengan akademisi "
    "dan lembaga riset untuk pengembangan teknologi berkelanjutan."
)

# ============================================================
# DAFTAR PUSTAKA YANG MASIH TERPAKAI (setelah persingkatan)
# ============================================================
NEW_DAFTAR_PUSTAKA = [
    "Ainurrohmah, S., & Sudarti, S. (2022). Analisis Perubahan Iklim dan Global Warming yang Terjadi di Indonesia. Jurnal Fisika dan Pembelajarannya, 12(1), 22–29.",
    "Amri, A., Akhirman, A., Zahrani, A., & Rizki, C. (2024). Dampak bencana kebakaran hutan terhadap lingkungan dan ekonomi masyarakat. Jurnal Kebencanaan Indonesia, 6(1), 34–45.",
    "Andrianarivony, H. S., & Akhloufi, M. A. (2024). Machine Learning and Deep Learning for Wildfire Spread Prediction: A Review. Fire, 7(4), 122. https://doi.org/10.3390/fire7040122",
    "Aydin, B., Selvi, E., Tao, J., & Starek, M. J. (2019). Use of Fire-Extinguishing Balls for a Conceptual System of Drone-Assisted Wildfire Fighting. Drones, 3(3), 56. https://doi.org/10.3390/drones3030056",
    "Braz, D., dkk. (2021). Providing Energy Self-Sufficiency to LoRaWAN Nodes by Means of Thermoelectric Generators (TEGs). Energies, 14(21), 7120. https://doi.org/10.3390/en14217322",
    "Cahyono, S. A., Warsito, S. P., Andayani, W., & Darwanto, D. H. (2015). Faktor-faktor yang mempengaruhi kebakaran hutan di Indonesia dan implikasi kebijakannya. Jurnal Analisis Kebijakan Kehutanan, 12(1), 101–112. https://doi.org/10.23960/jsl13103-112",
    "Delgado, C., Sanz, J. M., Blondia, C., & Famaey, J. (2020). Batteryless LoRaWAN Communications Using Energy Harvesting: Modeling and Characterization. IEEE Internet of Things Journal, 8(9), 7382–7397. https://doi.org/10.1109/jiot.2020.3019140",
    "Enriquez, L., Ortega, K., Ccopi, D., Rios, C., Urquizo, J., Patricio, S., Alejandro, L., Oliva-Cruz, M., Barboza, E., & Pizarro, S. (2025). Detecting Changes in Soil Fertility Properties Using Multispectral UAV Images and Machine Learning in Central Peru. AgriEngineering, 7(3), 70. https://doi.org/10.3390/agriengineering7030070",
    "Firmansyah, I. L., Wati, A. I., Sari, I. P., Syifa, A. M., & Radianto, D. O. (2024). Dampak Perubahan Iklim Terhadap Kebakaran Hutan di Indonesia. Jurnal Geografi Lingkungan, 15(2), 88–97.",
    "Garcia, D., Martinez, P., & Lopez, R. (2022). Autonomous Drone Navigation for Wildfire Monitoring Using Thermal and RGB Sensors. IEEE Robotics and Automation Letters, 7(2), 3412–3419.",
    "Harrison, M. E., Page, S. E., & Limin, S. H. (2009). The global impact of Indonesian forest fires. Biologist, 56(3), 156–163.",
    "Li, Y., Zhang, H., & Chen, X. (2021). Forest Fire Detection Using Deep Learning and Remote Sensing Data. Remote Sensing, 13(15), 2980. https://doi.org/10.3390/rs13152980",
    "Liu, X., Nardari, G. V., Cladera, F., Tao, Y., Zhou, A., Donnelly, T., Qu, C., Chen, S. W., Romero, R. A. F., Taylor, C. J., & Kumar, V. (2022). Large-Scale Autonomous Flight With Real-Time Semantic SLAM Under Dense Forest Canopy. IEEE Robotics and Automation Letters, 7(2), 5512–5519. https://doi.org/10.1109/lra.2022.3154047",
    "Michalczuk, M., dkk. (2022). Development of a Self-Sufficient LoRaWAN Sensor Node with Flexible and Glass Dye-Sensitized Solar Cells. Sensors, 22(14), 5210. https://doi.org/10.3390/en15051635",
    "Mulyasih, H., Akbar, L. A., Ramadhan, M. L., Cesnanda, A. F., Putra, R. A., Irwansyah, R., & Nugroho, Y. S. / UI Research Team. (2022). Experimental study on peat fire suppression through water injection in laboratory scale. Alexandria Engineering Journal, 61(12), 12525–12537. https://doi.org/10.1016/j.aej.2022.06.036",
    "Page, S. E., Siegert, F., Rieley, J. O., Boehm, H. D. V., Jaya, A., & Limin, S. (2002). The amount of carbon released from peat and forest fires in Indonesia during 1997. Nature, 420(6911), 61–65. https://doi.org/10.1038/nature01131",
    "Pasai, G. (2020). Dampak kebakaran hutan dan lahan terhadap kesehatan masyarakat. Jurnal Ilmiah Kesehatan, 19(2), 78–85.",
    "Pinem, M., Sitorus, R., & Harahap, M. (2022). Analisis kejadian kebakaran hutan dan lahan di Indonesia dan strateginya. Jurnal Pengelolaan Sumberdaya Alam dan Lingkungan, 12(3), 415–426.",
    "Rajan, A., Sravan, K. K., Hisana, C., Nazil, M., Shan, M., Alby, N. S., & Sajeesh, P. (2026). Designing a drone-based system for optimized seed ball deployment in reforestation applications. European Journal of Forest Engineering, 12(1), 70–78. https://doi.org/10.33904/ejfe.1802823",
    "Ramadan, M. N., Basmaji, T., Gad, A., Hamdan, H., Akgün, B. T., Ali, M. A., Alkhedher, M., & Ghazal, M. (2024). Towards Early Forest Fire Detection and Mitigation Using UAVs Equipped with AI and Thermal Imaging. Drones, 8(2), 64. https://doi.org/10.3390/drones8020064",
    "Schammel, M. H., Gold, S. J., & McCurry, D. L. (2024). Metals in Wildfire Suppressants. Environmental Science & Technology Letters, 11(3), 210–216. https://doi.org/10.1021/acs.estlett.4c00727",
    "Shmuel, A., & Heifetz, E. (2022). Global Wildfire Susceptibility Mapping Based on Machine Learning Models. Forests, 13(7), 1050. https://doi.org/10.3390/f13071050",
    "Shteto, G., Werden, L., Villa, M., Tiburcio, J., & Cherif, E. (2025). Assessing UAV direct-seeding for tropical forest restoration: carbon sequestration potential and cost efficiency. EcoEvoRxiv Preprint. https://doi.org/10.32942/x2n041",
    "Syaufina, L. (2021). Kebakaran Hutan dan Lahan di Indonesia: Perilaku Api, Penyebab, dan Dampaknya. Bogor: IPB Press.",
    "Triasto, A. G. H. (2019). Pemanfaatan thermal camera untuk sistem monitoring dan deteksi dini kebakaran hutan. Jurnal Teknologi Informasi dan Komunikasi, 10(1), 15–24.",
    "Umar, M., Pratama, R., & Nugraha, A. (2023). Rancang bangun sistem pneumatic bertekanan tinggi untuk peluncuran selongsong pemadam api pada UAV. Jurnal Teknik Mesin dan Otomasi, 11(2), 89–98.",
    "Widiatmoko, C., Nugroho, B., & Hidayat, T. (2022). Dampak pencemaran udara akibat kebakaran hutan dan lahan terhadap kesehatan masyarakat. Jurnal Kesehatan Lingkungan, 14(4), 210–219.",
    "World Resources Institute Indonesia. (2024). Kebakaran Hutan Global Meningkat Drastis dalam Dua Dekade Terakhir. Jakarta: WRI Indonesia.",
    "Zhao, S., Zhang, H., Wang, P., Nogueira, L., & Scherer, S. (2021). Super Odometry: IMU-centric LiDAR-Visual-Inertial Estimator for Challenging Environments. IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS), 5620–5627. https://doi.org/10.1109/iros51168.2021.9635862",
]

# ============================================================
# IDENTIFIKASI RANGE PARAGRAF YANG AKAN DIGANTI
# Berdasarkan struktur dokumen yang sudah dibaca:
# BAB 2 heading di elem 42 (si:7285)
# 2.1 heading di elem 43 (si:7301)
# 2.2 heading di elem 60 (si:10771)
# 2.2.1 heading di elem 63 (si:11590)
# 2.2.2 heading di elem 72 (si:14150)
# 2.2.3 heading di elem 103 (si:22510)
# 2.2.4 heading di elem 115 (si:26137)
# 2.2.5 heading di elem 141 (si:32088)
# 2.3 heading di elem 161 (si:38522)
# 2.4 heading di elem 174 (si:41423)
# BAB 3 heading di elem 190 (si:44817)
# DAFTAR PUSTAKA heading di elem 202 (si:50874)
# LAMPIRAN heading di elem 242 (si:57699)
# ============================================================

# Kita akan delete semua NORMAL_TEXT dalam range setiap subbab,
# lalu insert paragraf baru setelah heading masing-masing.

# Helper: kumpulkan semua elem NORMAL_TEXT (bukan gambar) dalam range elem index
def get_normal_text_paras(elem_start, elem_end):
    """Return paragraphs yang bisa didelete (NORMAL_TEXT bukan gambar/image)."""
    result = []
    for p in all_paras:
        if p["idx"] >= elem_start and p["idx"] < elem_end:
            if p["style"] == "NORMAL_TEXT" and not p["text"].startswith("[IMAGE:") and p["text"]:
                result.append(p)
    return result

# Kumpulkan semua operasi delete (dari terbesar ke terkecil)
delete_ranges = []

# 2.4 normal text: elem 175-188 (sebelum BAB 3 di 190)
paras_24 = get_normal_text_paras(175, 190)
for p in paras_24:
    delete_ranges.append((p["si"], p["ei"] - 1, "2.4"))

# 2.3 normal text: elem 162-173 (sebelum 2.4 di 174)
paras_23 = get_normal_text_paras(162, 174)
for p in paras_23:
    delete_ranges.append((p["si"], p["ei"] - 1, "2.3"))

# 2.2.5 normal text: elem 142-160 (sebelum 2.3 di 161)
paras_225 = get_normal_text_paras(142, 161)
for p in paras_225:
    delete_ranges.append((p["si"], p["ei"] - 1, "2.2.5"))

# 2.2.4 normal text: elem 116-140 (sebelum 2.2.5 di 141)
paras_224 = get_normal_text_paras(116, 141)
for p in paras_224:
    delete_ranges.append((p["si"], p["ei"] - 1, "2.2.4"))

# 2.2.3 normal text: elem 104-114 (sebelum 2.2.4 di 115)
paras_223 = get_normal_text_paras(104, 115)
for p in paras_223:
    delete_ranges.append((p["si"], p["ei"] - 1, "2.2.3"))

# 2.2.2 normal text: elem 73-102 (sebelum 2.2.3 di 103)
paras_222 = get_normal_text_paras(73, 103)
for p in paras_222:
    delete_ranges.append((p["si"], p["ei"] - 1, "2.2.2"))

# 2.2.1 normal text: elem 64-69 (sebelum gambar dan 2.2.2 di 72)
paras_221 = get_normal_text_paras(64, 72)
for p in paras_221:
    delete_ranges.append((p["si"], p["ei"] - 1, "2.2.1"))

# 2.2 intro normal text: elem 61-62 (sebelum 2.2.1 heading di 63)
paras_22_intro = get_normal_text_paras(61, 63)
for p in paras_22_intro:
    delete_ranges.append((p["si"], p["ei"] - 1, "2.2_intro"))

# 2.1 normal text: elem 44-59 (sebelum 2.2 heading di 60)
paras_21 = get_normal_text_paras(44, 60)
for p in paras_21:
    delete_ranges.append((p["si"], p["ei"] - 1, "2.1"))

# Daftar Pustaka: elem 203-241 (sebelum LAMPIRAN di 242)
paras_dp = get_normal_text_paras(203, 242)
for p in paras_dp:
    delete_ranges.append((p["si"], p["ei"] - 1, "DAFTAR_PUSTAKA"))

# Sort dari terbesar ke terkecil
delete_ranges.sort(key=lambda x: x[0], reverse=True)

print(f"[INFO] Total delete operations: {len(delete_ranges)}")
for dr in delete_ranges[:5]:
    print(f"  [{dr[2]}] si={dr[0]}, ei={dr[1]}")
print("  ...")

# ============================================================
# FIND INSERT POSITIONS
# (posisi tepat setelah heading masing-masing subbab)
# ============================================================
def get_heading_endindex(keyword):
    for p in all_paras:
        if keyword in p["text"] and p["style"] in ("HEADING_1", "HEADING_2", "HEADING_3"):
            return p["ei"]  # kita insert setelah heading
    return None

# Posisi insert (endIndex heading = startIndex paragraf baru)
# Catatan: setelah delete, posisi akan bergeser. Kita gunakan pendekatan berbeda:
# insert SEBELUM delete agar tidak bergantung pada posisi yang berubah.
# Tapi lebih aman: kita lakukan dalam batch terpisah.

# ============================================================
# BUILD REQUESTS — Batch 1: DELETE semua paragraf lama
# ============================================================
requests_batch1 = []
for si, ei, label in delete_ranges:
    if si < ei:
        requests_batch1.append({
            "deleteContentRange": {
                "range": {"startIndex": si, "endIndex": ei}
            }
        })

print(f"\n[BATCH 1] Sending {len(requests_batch1)} delete operations...")
if requests_batch1:
    svc.documents().batchUpdate(
        documentId=DOC_ID,
        body={"requests": requests_batch1}
    ).execute()
    print("[BATCH 1] Done.")

# ============================================================
# Re-read dokumen setelah delete untuk mendapatkan posisi baru
# ============================================================
print("\n[INFO] Re-reading document after deletes...")
doc2 = svc.documents().get(documentId=DOC_ID).execute()
body2 = doc2.get("body", {}).get("content", [])

all_paras2 = []
for i, elem in enumerate(body2):
    if "paragraph" in elem:
        para = elem["paragraph"]
        style = para.get("paragraphStyle", {}).get("namedStyleType", "?")
        full_text = "".join(
            e.get("textRun", {}).get("content", "")
            for e in para.get("elements", [])
            if "textRun" in e
        )
        si = elem.get("startIndex")
        ei = elem.get("endIndex")
        all_paras2.append({"idx": i, "si": si, "ei": ei, "style": style, "text": full_text.strip()})

def find2(keyword):
    for p in all_paras2:
        if keyword in p["text"]:
            return p
    return None

# ============================================================
# BUILD REQUESTS — Batch 2: INSERT teks baru
# Urutan: dari indeks TERBESAR ke TERKECIL
# ============================================================
requests_batch2 = []

# Helper insert request
def make_insert(index, text):
    return {"insertText": {"location": {"index": index}, "text": text + "\n"}}

# DAFTAR PUSTAKA — insert setelah heading "DAFTAR PUSTAKA"
p_dp_heading = find2("DAFTAR PUSTAKA")
if p_dp_heading:
    # Insert dari bawah ke atas (last entry first)
    dp_insert_idx = p_dp_heading["ei"]
    dp_texts = list(reversed(NEW_DAFTAR_PUSTAKA))
    for dp_text in dp_texts:
        requests_batch2.append(make_insert(dp_insert_idx, dp_text))
    print(f"[INSERT] DAFTAR PUSTAKA at si={dp_insert_idx}")

# 2.4 — insert setelah heading
p_24_heading = find2("2.4 Langkah Strategis")
if p_24_heading:
    idx = p_24_heading["ei"]
    requests_batch2.append(make_insert(idx, TEXT_24_P2))
    requests_batch2.append(make_insert(idx, TEXT_24))
    print(f"[INSERT] 2.4 at si={idx}")

# 2.3 — insert setelah heading
p_23_heading = find2("2.3 Pihak yang Terlibat")
if p_23_heading:
    idx = p_23_heading["ei"]
    requests_batch2.append(make_insert(idx, TEXT_23_P2))
    requests_batch2.append(make_insert(idx, TEXT_23))
    print(f"[INSERT] 2.3 at si={idx}")

# 2.2.5 — insert setelah heading
p_225_heading = find2("2.2.5 Platform Data")
if p_225_heading:
    idx = p_225_heading["ei"]
    requests_batch2.append(make_insert(idx, TEXT_225_P2))
    requests_batch2.append(make_insert(idx, TEXT_225))
    print(f"[INSERT] 2.2.5 at si={idx}")

# 2.2.4 — insert setelah heading
p_224_heading = find2("2.2.4 Fase Forestoration")
if p_224_heading:
    idx = p_224_heading["ei"]
    requests_batch2.append(make_insert(idx, TEXT_224_P2))
    requests_batch2.append(make_insert(idx, TEXT_224))
    print(f"[INSERT] 2.2.4 at si={idx}")

# 2.2.3 — insert setelah heading
p_223_heading = find2("2.2.3 Fase Forestigation")
if p_223_heading:
    idx = p_223_heading["ei"]
    requests_batch2.append(make_insert(idx, TEXT_223_P2))
    requests_batch2.append(make_insert(idx, TEXT_223))
    print(f"[INSERT] 2.2.3 at si={idx}")

# 2.2.2 — insert setelah heading
p_222_heading = find2("2.2.2 Fase Foresight")
if p_222_heading:
    idx = p_222_heading["ei"]
    requests_batch2.append(make_insert(idx, TEXT_222_P2))
    requests_batch2.append(make_insert(idx, TEXT_222))
    print(f"[INSERT] 2.2.2 at si={idx}")

# 2.2.1 — insert setelah heading
p_221_heading = find2("2.2.1 Arsitektur Sistem")
if p_221_heading:
    idx = p_221_heading["ei"]
    requests_batch2.append(make_insert(idx, TEXT_221_P2))
    requests_batch2.append(make_insert(idx, TEXT_221))
    print(f"[INSERT] 2.2.1 at si={idx}")

# 2.2 intro — insert setelah heading "2.2 Tawaran Solusi"
p_22_heading = find2("2.2 Tawaran Solusi")
if p_22_heading:
    idx = p_22_heading["ei"]
    requests_batch2.append(make_insert(idx, TEXT_22_INTRO))
    print(f"[INSERT] 2.2 intro at si={idx}")

# 2.1 — insert setelah heading
p_21_heading = find2("2.1 Pemicu Gagasan")
if p_21_heading:
    idx = p_21_heading["ei"]
    requests_batch2.append(make_insert(idx, TEXT_21_P2))
    requests_batch2.append(make_insert(idx, TEXT_21))
    print(f"[INSERT] 2.1 at si={idx}")

# Urutan requests_batch2 harus dari TERBESAR ke TERKECIL agar posisi tidak bergeser
requests_batch2_sorted = list(requests_batch2)

print(f"\n[BATCH 2] Sending {len(requests_batch2_sorted)} insert operations...")
if requests_batch2_sorted:
    svc.documents().batchUpdate(
        documentId=DOC_ID,
        body={"requests": requests_batch2_sorted}
    ).execute()
    print("[BATCH 2] Done.")

print(f"\n[SUCCESS] Bab 2 dan Daftar Pustaka berhasil diperbarui!")
print(f"Link: https://docs.google.com/document/d/{DOC_ID}/edit")
