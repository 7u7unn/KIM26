#!/usr/bin/env python3
"""
Edit AI/ML Algorithm sections — Forestcue PKM-GFT 2026
Mengimplementasikan 4 algoritma spesifik sesuai permintaan:
  1. Prediksi risiko kebakaran: XGBoost + Random Forest (Ensemble)
  2. Prediksi penyebaran api: Cellular Automata + ConvLSTM
  3. Deteksi titik api & navigasi VIGIL: YOLOv8
  4. Rekomendasi benih: Random Forest Classifier + MCDM (AHP-TOPSIS)
Lengkap dengan referensi ilmiah dan rencana dataset.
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

def find_para(keyword):
    for elem in body:
        if "paragraph" not in elem: continue
        t = "".join(r.get("textRun",{}).get("content","")
                    for r in elem["paragraph"].get("elements",[]))
        if keyword in t:
            return {"si": elem["startIndex"], "ei": elem["endIndex"], "text": t}
    return None

# ── Temukan paragraf target ─────────────────────────────────────────────────
t_foresight   = find_para("Pada fase Foresight, VIGIL")
t_forestig_p1 = find_para("Ketika alarm peringatan dini terpicu, baik dari VIGIL")
t_forestor_2  = find_para("Sebelum penyebaran benih, VIGIL terlebih dahulu")
t_dashboard   = find_para("Platform GCS dan Dashboard Monitoring")

print("[CHECK] Target paragraphs:")
for name, t in [("Foresight",t_foresight),("Forestig-P1",t_forestig_p1),
                ("Forestor-scan",t_forestor_2),("Dashboard",t_dashboard)]:
    if t: print(f"  ✅ {name}: si={t['si']}, ei={t['ei']}")
    else: print(f"  ❌ {name}: NOT FOUND")

# ══════════════════════════════════════════════════════════════════════════════
# TEKS BARU 1 — Foresight: XGBoost + Random Forest + YOLOv8 (deteksi)
# ══════════════════════════════════════════════════════════════════════════════
NEW_FORESIGHT = (
    "Pada fase Foresight, VIGIL (Vigilance Intelligence Aerial Unit) melakukan patroli udara berkelanjutan "
    "memanfaatkan GPS Mapping, Geographic Information System (GIS), kamera thermal radiometrik, kamera RGB "
    "multispektral, dan sensor IoT untuk mendeteksi anomali termal dan titik panas secara real-time. Fase ini "
    "ditenagai oleh dua subsistem AI yang bekerja secara paralel:\n"
    "\n"
    "Subsistem 1 — Peta Risiko Kebakaran (XGBoost + Random Forest Ensemble). Model Ensemble XGBoost dan "
    "Random Forest digunakan untuk memetakan tingkat kerawanan wilayah secara spasial sebelum kebakaran "
    "terjadi. XGBoost terbukti mencapai akurasi prediksi kerawanan tertinggi (AUC >0,85) di antara algoritma "
    "ML lain dalam studi global wildfire susceptibility mapping (Shmuel & Heifetz, 2022), sementara Random "
    "Forest memberikan explainability melalui feature importance ranking. Penelitian di Indonesia menunjukkan "
    "XGBoost mencapai akurasi ~94,8% dalam pemodelan kerawanan kebakaran gambut Sumatera dan Kalimantan "
    "dengan teknik SMOTE-ENN untuk menangani ketidakseimbangan kelas. Rencana Dataset Training: "
    "(i) hotspot historis NASA FIRMS MODIS/VIIRS (2015–2024, resolusi 375 m–1 km); (ii) data cuaca harian "
    "BMKG (suhu, kelembaban relatif, kecepatan angin, curah hujan); (iii) data tinggi muka air gambut BRGM "
    "SIPALAGA; (iv) tutupan lahan dan peta kedalaman gambut BIG; (v) indeks vegetasi Sentinel-2 (NDVI, NBR, "
    "NDWI); serta (vi) data topografi SRTM/ALOS DEM. Fitur-fitur kunci yang paling berpengaruh berdasarkan "
    "literatur adalah kedalaman muka air gambut (groundwater level), kedekatan ke jalan/permukiman, NDVI, "
    "dan indeks El Niño/ENSO musiman.\n"
    "\n"
    "Subsistem 2 — Deteksi Titik Api Real-Time via VIGIL (YOLOv8). Ketika VIGIL melakukan patroli, kamera "
    "thermal dan RGB yang terpasang diproses secara real-time oleh model deteksi objek YOLOv8 yang "
    "dijalankan pada unit edge computing onboard. YOLOv8 dipilih karena arsitektur anchor-free-nya yang "
    "unggul dalam mendeteksi objek kecil (titik api awal/spot fire) pada citra drone dengan latensi rendah "
    "yang kritis untuk respons real-time. Studi terkini melaporkan model YOLOv8 yang dioptimalkan untuk UAV "
    "mencapai presisi >90% dan recall tinggi dalam mendeteksi asap dan titik api di lingkungan hutan kompleks "
    "(An Improved Wildfire Smoke Detection Based on YOLOv8 and UAV Images, MDPI Drones 2023). Modifikasi "
    "arsitektur seperti BiFormer attention module dan Wise-IoU loss function lebih lanjut meningkatkan akurasi "
    "deteksi objek kecil di citra termal beresolusi tinggi. Rencana Dataset Training YOLOv8: "
    "(i) dataset D-Fire (drone wildfire detection, open-source, >21.000 gambar) dan dataset FLAME2 "
    "(aerial fire/smoke imagery, IEEE); (ii) citra termal drone yang dikumpulkan selama uji lapangan Forestcue "
    "di Riau/Kalimantan; serta (iii) augmentasi data sintetis (random crop, flip, mosaic, color jitter) "
    "untuk meningkatkan robustness model terhadap variasi kondisi pencahayaan dan asap di hutan tropis. "
    "Output YOLOv8 berupa bounding box koordinat titik api dengan confidence score yang langsung dikirim ke "
    "GCS sebagai alert real-time.\n"
    "\n"
    "Integrasi kedua subsistem AI ini — peta risiko proaktif dari XGBoost/RF dan deteksi reaktif real-time "
    "dari YOLOv8 — membentuk lapisan deteksi yang komprehensif. Ketika anomali terdeteksi (baik dari VIGIL "
    "maupun node sensor CO/CO\u2082 tanah), GCS secara otomatis mengirimkan peringatan dini kepada Satgas "
    "Karhutla dan meluncurkan protokol respons BLAZE.\n"
    "\n"
    "(Gambar 2.3 Alur deteksi dua-lapis Fase Foresight: VIGIL YOLOv8 + Ground Sensor Network CO/CO\u2082)"
)

# ══════════════════════════════════════════════════════════════════════════════
# TEKS BARU 2 — Forestigation: YOLOv8 navigasi + CA-ConvLSTM fire spread
# ══════════════════════════════════════════════════════════════════════════════
NEW_FORESTIG_P1 = (
    "Ketika alarm peringatan dini terpicu — baik dari VIGIL yang mendeteksi titik api via YOLOv8 maupun "
    "dari node sensor CO/CO\u2082 yang mendeteksi smoldering gambut — GCS secara otomatis meluncurkan BLAZE "
    "(Broad-area Logistics for Active Zone Extinguishment) dari homebase terdekat. VIGIL tetap beroperasi "
    "di atas area, kini beralih fungsi menjadi panduan navigasi real-time bagi BLAZE: model YOLOv8 pada "
    "VIGIL terus memetakan posisi dan perkembangan titik api, mengirimkan koordinat ter-update ke BLAZE "
    "setiap beberapa detik.\n"
    "\n"
    "Navigasi Otonom BLAZE (LiDAR-Visual-Inertial SLAM). Navigasi otonom BLAZE di lingkungan GPS-denied "
    "di bawah kanopi hutan lebat diselesaikan menggunakan Sensor Fusion LiDAR-Visual-Inertial SLAM "
    "(Simultaneous Localization and Mapping) berbasis arsitektur Super Odometry (Zhao et al., CMU, 2021), "
    "di mana BLAZE mendeteksi batang pepohonan sebagai penanda spasial alami. Selain LiDAR, onboard YOLOv8 "
    "pada BLAZE juga digunakan untuk obstacle avoidance real-time — mendeteksi dan mengklasifikasikan "
    "rintangan seperti ranting, dahan, dan asap tebal yang dapat mengganggu trajektori terbang.\n"
    "\n"
    "Prediksi Penyebaran Api (Cellular Automata + ConvLSTM Hybrid). Untuk mengoptimalkan prioritas dan "
    "strategi pemadaman BLAZE, Forestcue menggunakan model prediksi penyebaran api spasiotemporal berbasis "
    "Hybrid Cellular Automata (CA) dan Convolutional LSTM (ConvLSTM). Pendekatan hybrid ini menggabungkan "
    "kelebihan dua paradigma: CA memodelkan dinamika propagasi api secara lokal sel-demi-sel berdasarkan "
    "aturan fisik (interaksi vegetasi, arah angin, topografi mikro), sedangkan ConvLSTM menangkap "
    "dependensi spasiotemporal jangka panjang dari data sekuensial citra satelit untuk memprediksi evolusi "
    "luasan terbakar (burned area) secara keseluruhan — melampaui akurasi model CA tradisional maupun "
    "Rothermel/FARSITE yang tidak dirancang untuk smoldering peat fire tropis (Andrianarivony & Akhloufi, "
    "2024; Khalaf et al., 2024). Rencana Dataset Training CA-ConvLSTM: (i) sekuens citra multitemporal "
    "Sentinel-2 (resolusi 10 m) dari area karhutla Sumatera dan Kalimantan 2015–2024; (ii) data arah dan "
    "kecepatan angin per jam BMKG; (iii) peta NDVI dan indeks kekeringan (NDWI/KBDI) temporal; serta "
    "(iv) data topografi SRTM dan peta kedalaman gambut BRGM. Model dilatih untuk memprediksi peta "
    "penyebaran api pada timestep t+1, t+3, dan t+6 jam ke depan. Output berupa probabilistic fire "
    "spread map yang divisualisasikan pada dashboard GCS untuk memandu keputusan rute pemadaman BLAZE.\n"
    "\n"
    "Strategi Pemadaman Dua Tahap (Two-Stage Suppression). Berdasarkan output prediksi CA-ConvLSTM dan "
    "klasifikasi jenis kebakaran dari YOLOv8:"
)

# ══════════════════════════════════════════════════════════════════════════════
# TEKS BARU 3 — Forestoration: RF Classifier + MCDM (AHP-TOPSIS)
# ══════════════════════════════════════════════════════════════════════════════
NEW_FORESTOR_SCAN = (
    "Sebelum penyebaran benih, VIGIL terlebih dahulu melakukan pemindaian multispektral pada lahan terdampak "
    "menggunakan dua subsistem AI yang bekerja secara sekuensial:\n"
    "\n"
    "Tahap A — Estimasi Kondisi Tanah (Random Forest Regression). Data citra multispektral VIGIL diolah "
    "menggunakan algoritma Random Forest Regression berbasis indeks vegetasi (NDVI, SAVI, Red-Edge, GNDVI) "
    "untuk memprediksi parameter kondisi tanah pasca-kebakaran secara spasial: kadar Nitrogen (N), Fosfor "
    "(P), Kalium (K), dan kelembaban tanah. Literatur multispektral UAV menunjukkan akurasi R\u00b2 >0,80 untuk "
    "semua parameter N, P, K (RF model: R\u00b2 = 0,72–0,87) dan R\u00b2 >0,85 untuk kelembaban tanah "
    "(studi Remote Sensing MDPI, 2023–2025). Rencana Dataset Training RF Regression: (i) citra multispektral "
    "drone (band Red, Green, Blue, RedEdge, NIR) yang dikumpulkan selama uji lapangan di Riau/Kalteng; "
    "(ii) pengukuran kondisi tanah in-situ sebagai ground truth (analisis laboratorium sampel tanah dari "
    "berbagai kedalaman); serta (iii) open dataset multispektral UAV dari studi padang rumput dan lahan pasca-"
    "kebakaran Australia (Shteto et al., 2025) dan Peru (Remote Sensing, 2023) sebagai pre-training.\n"
    "\n"
    "Tahap B — Rekomendasi Spesies Benih (Random Forest Classifier + MCDM AHP-TOPSIS). Output peta "
    "kondisi tanah dari Tahap A menjadi input bagi subsistem rekomendasi benih yang menggabungkan Random "
    "Forest Classifier dengan pendekatan Multi-Criteria Decision Making (MCDM) berbasis AHP (Analytic "
    "Hierarchy Process) dan TOPSIS (Technique for Order of Preference by Similarity to Ideal Solution). "
    "Alur kerjanya: (i) Random Forest Classifier mengklasifikasikan setiap piksel lahan ke dalam kelas "
    "kesesuaian habitat berdasarkan kombinasi fitur tanah (N, P, K, kelembaban, pH estimasi) dan kondisi "
    "iklim mikro (suhu, curah hujan historis BMKG); (ii) metode AHP kemudian digunakan untuk memberikan "
    "bobot pada kriteria keputusan multi-dimensi — seperti kecocokan ekologis spesies, toleransi keasaman "
    "gambut, laju pertumbuhan, dan nilai ekosistem jangka panjang — berdasarkan basis pengetahuan dari "
    "ahli kehutanan tropis dan panduan restorasi BRGM; (iii) TOPSIS meranking kandidat spesies lokal "
    "pionir tropis berdasarkan kedekatan dengan solusi ideal untuk kondisi lahan spesifik tersebut, "
    "menghasilkan rekomendasi spesies yang terdokumentasi dan dapat dipertanggungjawabkan secara ilmiah. "
    "Spesies kandidat mencakup antara lain: Shorea spp. (Dipterocarpaceae) untuk lahan mineral, "
    "Combretocarpus rotundatus dan Syzygium spp. untuk gambut, serta spesies Fabaceae pioneer "
    "(Acacia mangium sebagai nurse crop) untuk tanah sangat terdegradasi. Rencana Dataset MCDM: "
    "(i) database ekologi spesies pohon tropis Indonesia (Flora Malesiana, LIPI/BRIN); (ii) data "
    "ground truth pertumbuhan spesies dari plot restorasi gambut BRGM; serta (iii) hasil survei lapangan "
    "uji coba aerial seeding Forestcue fase Tahap 3. Integrasi RF Classifier dan MCDM ini memastikan "
    "bahwa setiap keputusan rekomendasi benih bersifat transparan, dapat diaudit, dan selaras dengan "
    "tujuan restorasi ekosistem gambut nasional (Rajan et al., 2026)."
)

# ══════════════════════════════════════════════════════════════════════════════
# TEKS BARU 4 — Dashboard: ringkasan 4 algoritma AI + tabel
# ══════════════════════════════════════════════════════════════════════════════
NEW_DASHBOARD = (
    "Platform GCS dan Dashboard Monitoring. Seluruh data dari VIGIL, BLAZE, dan Ground Sensor Network "
    "dikompilasi pada Ground Control System berbasis data fusion. GCS mengintegrasikan output dari keempat "
    "subsistem AI Forestcue secara terpadu:\n"
    "\n"
    "Ringkasan Subsistem AI Forestcue:\n"
    "(1) Peta Risiko Kebakaran — XGBoost + Random Forest Ensemble: menghasilkan peta kerawanan harian "
    "diperbarui setiap 6 jam berdasarkan data FIRMS, BMKG, BRGM, dan Sentinel-2. Threshold alert: zona "
    "risiko >0,75 (skala 0–1) memicu penerbangan patroli VIGIL terjadwal.\n"
    "(2) Prediksi Penyebaran Api — Cellular Automata + ConvLSTM Hybrid: menghasilkan peta probabilistik "
    "penyebaran api untuk t+1, t+3, dan t+6 jam ke depan. Output digunakan GCS untuk memandu jalur terbang "
    "BLAZE dan mengalokasikan unit pemadaman secara optimal.\n"
    "(3) Deteksi Titik Api & Navigasi — YOLOv8 (onboard VIGIL dan BLAZE): memberikan bounding box "
    "real-time titik api dengan confidence score, serta obstacle detection untuk navigasi BLAZE di "
    "lingkungan GPS-denied. Latensi inferensi: <50 ms pada edge computing unit.\n"
    "(4) Rekomendasi Benih — Random Forest Classifier + MCDM AHP-TOPSIS: menghasilkan peta rekomendasi "
    "spesies benih per plot lahan pasca-kebakaran (resolusi ~10 m/piksel), terintegrasi langsung ke sistem "
    "kendali dispenser BLAZE Modul Seeder.\n"
    "\n"
    "Dashboard ini terintegrasi dengan sistem SiPongi+ (KLHK) dan data groundwater level BRGM (SIPALAGA) "
    "untuk mengisi gap yang tidak terjangkau sistem monitoring existing, serta menampilkan jalur terbang "
    "dan status misi real-time VIGIL dan BLAZE kepada operator GCS.\n"
    "\n"
    "(Gambar 2.9 Arsitektur AI Forestcue: pipeline 4 subsistem dari data input hingga keputusan aksi)"
)

# ══════════════════════════════════════════════════════════════════════════════
# EKSEKUSI: proses dari indeks terbesar ke terkecil
# ══════════════════════════════════════════════════════════════════════════════
edits = [
    ("Dashboard",    t_dashboard,   NEW_DASHBOARD),
    ("Forestor-scan",t_forestor_2,  NEW_FORESTOR_SCAN),
    ("Forestig-P1",  t_forestig_p1, NEW_FORESTIG_P1),
    ("Foresight",    t_foresight,   NEW_FORESIGHT),
]

# Sort descending by startIndex
edits.sort(key=lambda x: x[1]["si"], reverse=True)

requests = []
for name, target, new_text in edits:
    si = target["si"]
    ei = target["ei"] - 1
    print(f"[QUEUE] {name}: delete {si}-{ei}, insert new text ({len(new_text)} chars)")
    requests.append({"deleteContentRange": {"range": {"startIndex": si, "endIndex": ei}}})
    requests.append({"insertText": {"location": {"index": si}, "text": new_text}})

print(f"\n[UPDATING] Sending {len(requests)} operations to Google Docs API...")
result = svc.documents().batchUpdate(
    documentId=DOC_ID, body={"requests": requests}
).execute()

print(f"[SUCCESS] {len(result.get('replies',[]))} operations applied.")
print(f"URL: https://docs.google.com/document/d/{DOC_ID}/edit")

# Verifikasi
print("\n[VERIFY]")
doc2 = svc.documents().get(documentId=DOC_ID).execute()
checks = {
    "YOLOv8 deteksi titik api": "YOLOv8",
    "XGBoost ensemble": "XGBoost",
    "CA + ConvLSTM": "ConvLSTM",
    "MCDM AHP-TOPSIS": "AHP-TOPSIS",
    "Dataset FIRMS": "NASA FIRMS",
    "Dataset Sentinel-2 CA": "Sentinel-2",
    "Dataset D-Fire YOLOv8": "D-Fire",
    "RF Classifier benih": "Random Forest Classifier",
    "Gambar 2.9 AI pipeline": "Gambar 2.9",
}
all_text = ""
for elem in doc2.get("body",{}).get("content",[]):
    if "paragraph" not in elem: continue
    all_text += "".join(r.get("textRun",{}).get("content","")
                        for r in elem["paragraph"].get("elements",[]))

for name, kw in checks.items():
    found = kw in all_text
    print(f"  {'✅' if found else '❌'} {name}")
