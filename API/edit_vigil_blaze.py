#!/usr/bin/env python3
"""
Edit tambahan: Sesuaikan referensi VIGIL & BLAZE di section Forestigation,
Foresight, dan Forestoration. Ganti "UAV Surveillance", "UAV pemadam", 
"Bio-Drone Seeder" dengan nama VIGIL & BLAZE secara konsisten.
Juga tambahkan penjelasan detachable mounting BLAZE di section Forestoration.
"""

from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA,
    scopes=["https://www.googleapis.com/auth/documents"]
)
docs_service = build("docs", "v1", credentials=docs_creds)

doc = docs_service.documents().get(documentId=DOC_ID).execute()
body_content = doc.get("body", {}).get("content", [])

print("[INFO] Scanning for additional target sections...")

paragraphs = []
for elem in body_content:
    if "paragraph" not in elem:
        continue
    text = "".join(
        r.get("textRun", {}).get("content", "")
        for r in elem["paragraph"].get("elements", [])
    )
    paragraphs.append({
        "si": elem.get("startIndex"),
        "ei": elem.get("endIndex"),
        "text": text,
        "style": elem["paragraph"].get("paragraphStyle", {}).get("namedStyleType", "?")
    })


def find_para(keyword):
    for p in paragraphs:
        if keyword in p["text"]:
            return p
    return None


def find_all_para(keyword):
    return [p for p in paragraphs if keyword in p["text"]]


# ============================================================
# TARGET: Paragraf Foresight (2.2.2)
# ============================================================
target_foresight = find_para("Pada tahap Foresight, drone berfungsi pada fase pemantauan dengan memanfaatkan GPS Mapping")

# TARGET: Forestigation - paragraf pertama (yang VIGIL luncurkan BLAZE)
target_forest_p1 = find_para("Ketika alarm peringatan dini terpicu, UAV pemadam diluncurkan")

# TARGET: Forestoration - paragraf utama  
target_forestoration = find_para("Setelah kebakaran berhasil dipadamkan, drone kemudian memasuki tahap akhir, yaitu Forestoration")

print(f"[TARGET - Foresight] Found: {bool(target_foresight)}")
if target_foresight:
    print(f"  si={target_foresight['si']}, preview: {target_foresight['text'][:120]}")

print(f"\n[TARGET - Forestigation P1] Found: {bool(target_forest_p1)}")
if target_forest_p1:
    print(f"  si={target_forest_p1['si']}, preview: {target_forest_p1['text'][:120]}")

print(f"\n[TARGET - Forestoration] Found: {bool(target_forestoration)}")
if target_forestoration:
    print(f"  si={target_forestoration['si']}, preview: {target_forestoration['text'][:120]}")


# ============================================================
# TEKS BARU — Foresight (dengan nama VIGIL)
# ============================================================
NEW_FORESIGHT = (
    "Pada fase Foresight, VIGIL (Vigilance Intelligence Aerial Unit) melakukan patroli udara berkelanjutan "
    "memanfaatkan GPS Mapping, Geographic Information System (GIS), kamera thermal radiometrik, kamera RGB "
    "multispektral, dan sensor IoT untuk mendeteksi anomali termal dan titik panas secara real-time. Menurut "
    "Triasto, A. G. H. (2019), thermal camera mampu memonitor kondisi secara otomatis sehingga potensi kebakaran "
    "dapat dideteksi lebih awal. Namun, kemampuan deteksi termal dari udara menghadapi tantangan signifikan di "
    "bawah kanopi hutan hujan tropis yang lebat, di mana tutupan pohon dapat menghalangi heat signature api "
    "smoldering gambut di bawah tanah. Oleh karena itu, VIGIL bekerja sinergis dengan Jaringan Sensor Tanah "
    "(Ground IoT Sensor Network) yang mendeteksi lonjakan konsentrasi gas CO/CO\u2082 sebagai indikator awal "
    "kebakaran gambut bawah permukaan — jauh sebelum api muncul dan terdeteksi kamera termal.\n"
    "\n"
    "Selain deteksi, VIGIL juga menjalankan fungsi prediksi risiko berbasis AI. Model Ensemble XGBoost + Random "
    "Forest dilatih menggunakan dataset historis kebakaran hutan Indonesia (NASA FIRMS MODIS/VIIRS), data cuaca "
    "harian BMKG, data topografi SRTM/ALOS DEM, dan data tinggi muka air gambut BRGM (SIPALAGA) untuk memetakan "
    "zona kerawanan dengan nilai AUC >0,85 (Shmuel & Heifetz, 2022). Ketika anomali terdeteksi — baik oleh "
    "VIGIL dari udara maupun oleh node sensor gas dari darat — GCS secara otomatis mengirimkan peringatan dini "
    "kepada Satgas Karhutla dan meluncurkan protokol respons BLAZE.\n"
    "\n"
    "(Gambar 2.3 Alur deteksi dua-lapis Fase Foresight: VIGIL + Ground Sensor Network)"
)

# ============================================================
# TEKS BARU — Forestigation paragraf pertama (dengan nama VIGIL & BLAZE)
# ============================================================
NEW_FOREST_P1 = (
    "Ketika alarm peringatan dini terpicu — baik dari VIGIL yang mendeteksi titik panas udara maupun dari node "
    "sensor CO/CO\u2082 yang mendeteksi smoldering gambut — GCS secara otomatis meluncurkan BLAZE (Broad-area "
    "Logistics for Active Zone Extinguishment) dari homebase terdekat. VIGIL tetap beroperasi di atas area untuk "
    "memberikan data visual dan termal real-time kepada BLAZE selama misi pemadaman berlangsung. Navigasi otonom "
    "BLAZE di lingkungan tanpa sinyal GPS (GPS-denied environment) di bawah kanopi hutan lebat diselesaikan "
    "menggunakan teknologi Sensor Fusion LiDAR-Visual-Inertial SLAM (Simultaneous Localization and Mapping) "
    "berbasis arsitektur Super Odometry (CMU, 2021), di mana BLAZE mendeteksi batang pepohonan sebagai penanda "
    "spasial alami untuk navigasi dan penghindaran rintangan secara real-time. Untuk mengoptimalkan prioritas "
    "pemadaman, Forestcue menggunakan model prediksi penyebaran api spasiotemporal CNN-LSTM Hybrid yang "
    "disesuaikan dengan karakteristik hutan tropis dan lahan gambut Indonesia — menggantikan model "
    "Rothermel/FARSITE yang tidak cocok untuk smoldering peat fire tropis (Andrianarivony & Akhloufi, 2024). "
    "Hasil prediksi digunakan untuk menentukan prioritas zona pemadaman sehingga BLAZE dapat difokuskan pada "
    "area dengan risiko penyebaran tertinggi."
)

# ============================================================
# TEKS BARU — Forestoration (dengan nama BLAZE + detachable mounting)
# ============================================================
NEW_FORESTORATION = (
    "Setelah kebakaran berhasil dipadamkan dan area dinyatakan aman oleh VIGIL, BLAZE memasuki fase akhir "
    "Forestoration dengan melakukan pergantian modul misi di homebase. Modul Pemadaman dilepas dan diganti "
    "dengan Modul Seeder melalui sistem mounting detachable (dapat diganti) yang dirancang untuk pergantian "
    "cepat di lapangan. Dengan Modul Seeder terpasang, BLAZE kini beroperasi sebagai Bio-Drone Seeder — wahana "
    "pembenih presisi untuk regenerasi kawasan hutan pasca-kebakaran.\n"
    "\n"
    "Sebelum penyebaran benih, VIGIL terlebih dahulu melakukan pemindaian multispektral pada lahan terdampak. "
    "Data citra diolah menggunakan algoritma Random Forest Regression berbasis indeks vegetasi (NDVI, SAVI, "
    "Red-Edge) untuk memprediksi kadar Nitrogen (N), Fosfor (P), Kalium (K), dan kelembaban tanah pasca-"
    "kebakaran dengan akurasi R\u00b2 >0,80 (studi multispektral UAV, 2023). Hasil analisis ini menjadi input "
    "bagi sistem AI untuk merekomendasikan pemilihan spesies pionir tropis lokal yang adaptif terhadap "
    "kondisi tanah pasca-kebakaran — seperti Shorea spp. (Dipterocarpaceae) atau spesies Fabaceae pionir "
    "untuk lahan gambut Kalimantan dan Sumatera.\n"
    "\n"
    "BLAZE menyebarkan benih dalam bentuk kapsul seed ball biodegradable: benih diselimuti campuran kompos, "
    "lempung, nutrisi tambahan, dan agen antijamur (seed coating) untuk meningkatkan tingkat perkecambahan "
    "di lahan pasca-kebakaran yang biasanya bersifat asam dan miskin nutrisi. Studi literatur menunjukkan "
    "bahwa direct seeding dengan modifikasi seed coating ini mampu meningkatkan germination rate dari "
    "di bawah 10% (pada kondisi tanpa perlakuan) menjadi 30–60% untuk spesies pioneer tropis (Rajan et al., "
    "2026). Hasil lebih jauh menunjukkan akumulasi biomassa 2x lipat dibanding penanaman manual dalam 1,5–2,5 "
    "tahun (Shteto et al., 2025). Timing optimal penyebaran benih adalah 2–4 minggu setelah hujan pertama "
    "pascakebakaran, ketika tanah masih lembab namun api telah benar-benar padam. Setelah penyebaran, VIGIL "
    "melakukan monitoring NDVI berkala untuk mengevaluasi keberhasilan revegetasi dan memandu putaran "
    "penyebaran berikutnya jika diperlukan.\n"
    "\n"
    "(Gambar 2.5 Mekanisme detachable mounting BLAZE: Modul Pemadaman ↔ Modul Seeder)\n"
    "(Gambar 2.6 Alur kerja Fase Forestoration: VIGIL multispektral scan → AI rekomendasi spesies → BLAZE seed deployment → VIGIL NDVI monitoring)"
)

# ============================================================
# EKSEKUSI — urut dari indeks besar ke kecil
# ============================================================
targets = []
if target_forestoration:
    targets.append(("Forestoration", target_forestoration))
if target_foresight:
    targets.append(("Foresight", target_foresight))
if target_forest_p1:
    targets.append(("Forestigation-P1", target_forest_p1))

# Sort by startIndex descending (edit yang paling besar indeks dulu)
targets.sort(key=lambda x: x[1]["si"], reverse=True)

print(f"\n[INFO] Will process {len(targets)} edits in reverse-index order:")
for name, t in targets:
    print(f"  - {name}: si={t['si']}, ei={t['ei']}")

update_requests = []

for name, target in targets:
    si = target["si"]
    ei = target["ei"] - 1  # exclude trailing newline

    if name == "Forestoration":
        new_text = NEW_FORESTORATION
    elif name == "Foresight":
        new_text = NEW_FORESIGHT
    elif name == "Forestigation-P1":
        new_text = NEW_FOREST_P1
    else:
        continue

    update_requests.append({
        "deleteContentRange": {
            "range": {"startIndex": si, "endIndex": ei}
        }
    })
    update_requests.append({
        "insertText": {
            "location": {"index": si},
            "text": new_text
        }
    })

print(f"\n[UPDATING] Sending {len(update_requests)} operations...")
result = docs_service.documents().batchUpdate(
    documentId=DOC_ID,
    body={"requests": update_requests}
).execute()

print(f"\n[SUCCESS] Document updated!")
print(f"  Replies: {len(result.get('replies', []))} operations applied")
print(f"  Document: https://docs.google.com/document/d/{DOC_ID}/edit")

# Verifikasi
print("\n[VERIFY] Quick check...")
doc2 = docs_service.documents().get(documentId=DOC_ID).execute()
checks = {
    "VIGIL patroli": "patroli udara berkelanjutan",
    "BLAZE diluncurkan": "meluncurkan BLAZE",
    "Detachable mounting": "mounting detachable",
    "Seed coating forestoration": "seed coating ini mampu meningkatkan germination rate",
}

for name, kw in checks.items():
    found = False
    for elem in doc2.get("body", {}).get("content", []):
        if "paragraph" not in elem:
            continue
        text = "".join(
            r.get("textRun", {}).get("content", "")
            for r in elem["paragraph"].get("elements", [])
        )
        if kw in text:
            found = True
            break
    status = "✅" if found else "❌"
    print(f"  {status} {name}")
