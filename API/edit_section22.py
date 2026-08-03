#!/usr/bin/env python3
"""
Edit Section 2.2 — Tawaran Solusi (Forestcue PKM-GFT 2026)
Sesuai instruksi prompt.md:
  - 2 drone kustom: Drone A (VIGIL — surveillance) & Drone B (BLAZE — action)
  - Pipeline: A surveil → B reaksi → detachable mounting (extinguisher ↔ seeder)
  - IoT: CO/CO2 + LoRaWAN + TEG self-sustainable
  - Placeholder gambar & file mermaid diagram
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

# ============================================================
# Baca dokumen
# ============================================================
doc = docs_service.documents().get(documentId=DOC_ID).execute()
body_content = doc.get("body", {}).get("content", [])

print("[INFO] Scanning for target sections...")

# Tampung semua paragraf beserta posisi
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


# ============================================================
# TARGET PARAGRAF YANG PERLU DIUBAH
# ============================================================

# 1. Paragraf 2.2.1 Arsitektur Sistem (elem 60, si~10843)
#    Perlu diganti dengan arsitektur 2 drone kustom VIGIL & BLAZE
target_arsitektur = find_para("Ekosistem Forestcue dirancang sebagai sistem terintegrasi yang menggabungkan armada drone")
# Paragraf ini berisi: "komponen perangkat keras Forestcue terdiri atas: (1) UAV Surveillance ... DJI Matrice 400..."

# 2. Paragraf 2.2.5 Platform Data dan Dashboard Monitoring (elem 83, si~18902)
#    Perlu ditambahkan bagian IoT: CO/CO2 + LoRaWAN + TEG
target_iot = find_para("Forestcue memanfaatkan jaringan IoT untuk menghubungkan seluruh drone")

# Print temuan
print(f"[TARGET 1 - Arsitektur] Found: {bool(target_arsitektur)}")
if target_arsitektur:
    print(f"  si={target_arsitektur['si']}, ei={target_arsitektur['ei']}")
    print(f"  Preview: {target_arsitektur['text'][:150]}...")

print(f"\n[TARGET 2 - IoT Platform] Found: {bool(target_iot)}")
if target_iot:
    print(f"  si={target_iot['si']}, ei={target_iot['ei']}")
    print(f"  Preview: {target_iot['text'][:150]}...")

# ============================================================
# TEKS BARU — 2.2.1 Arsitektur: VIGIL & BLAZE Drone
# ============================================================
NEW_ARSITEKTUR = (
    "Ekosistem Forestcue dirancang sebagai sistem terintegrasi yang menyinergikan dua unit drone kustom "
    "terspesialisasi dan jaringan sensor tanah nirkabel. Berbeda dari drone komersial siap pakai, kedua wahana "
    "ini dirancang khusus untuk kondisi operasional hutan tropis dan lahan gambut Indonesia — meskipun referensi "
    "teknis spesifikasi dapat merujuk pada platform sejenis seperti DJI Matrice 400 (surveilans) dan DJI Agras T40 "
    "(penyemprotan) sebagai baseline desain. Arsitektur ini mengatasi keterbatasan fundamental payload fisik satu "
    "drone tunggal yang tidak mungkin mengemban seluruh misi secara bersamaan.\n"
    "\n"
    "Drone VIGIL (Vigilance Intelligence Aerial Unit) — Satuan Udara Pemantau Intelijen — berperan sebagai "
    "mata dan otak udara sistem Forestcue. VIGIL merupakan drone quadcopter kustom kelas menengah yang dilengkapi "
    "kamera thermal radiometrik resolusi tinggi, kamera RGB multispektral, modul LiDAR ringan untuk pemetaan "
    "3D kanopi, serta unit pemrosesan tepi (edge computing unit) untuk inferensi model AI secara real-time di "
    "lapangan. VIGIL bertugas melakukan patroli udara berkelanjutan, mendeteksi anomali termal dan kebakaran "
    "permukaan, serta melaporkan koordinat presisi hotspot ke Ground Control System (GCS).\n"
    "\n"
    "Drone BLAZE (Broad-area Logistics for Active Zone Extinguishment) — Satuan Logistik Aktif Zona Kebakaran — "
    "berperan sebagai tangan respons lapangan sistem Forestcue. BLAZE merupakan drone hexacopter kustom kelas berat "
    "yang dirancang dengan kapasitas daya angkut signifikan dan sistem mounting detachable (dapat diganti) untuk "
    "dua modul misi yang berbeda: (a) Modul Pemadaman — membawa tangki water-based wetting agent dan dispenser "
    "pneumatik fire-extinguishing ball berbahan Mono-Ammonium Phosphate (MAP); serta (b) Modul Seeder — membawa "
    "dispenser pneumatik kapsul benih biodegradable untuk fase Forestoration. Pergantian antar-modul dilakukan di "
    "homebase sesuai dengan kebutuhan misi yang diperintahkan GCS.\n"
    "\n"
    "Jaringan Sensor Tanah (Ground IoT Sensor Network) merupakan komponen ketiga yang melengkapi dua wahana "
    "udara di atas. Node-node sensor self-sustainable ini dipasang di area prioritas karhutla dan bekerja "
    "secara terus-menerus untuk deteksi dini kebakaran gambut bawah permukaan yang tidak dapat dijangkau kamera "
    "termal drone. Arsitektur lengkap sistem ini dan hubungan antar-komponen dijelaskan lebih lanjut pada "
    "sub-bab berikutnya.\n"
    "\n"
    "(Gambar 2.1 Arsitektur sistem Forestcue: VIGIL, BLAZE, dan Ground Sensor Network)"
)

# ============================================================
# TEKS BARU — Tambahkan setelah heading 2.2.5 / ganti isi IoT section
# ============================================================
# Target: ganti isi paragraf Platform Data (si~18902) dengan versi yang
# mencakup IoT CO/CO2 + LoRaWAN + TEG

OLD_IOT_ANCHOR = "Forestcue memanfaatkan jaringan IoT untuk menghubungkan seluruh drone"

NEW_IOT_SECTION = (
    "Forestcue memanfaatkan arsitektur data berlapis untuk menghubungkan seluruh komponen sistem — VIGIL, BLAZE, "
    "dan Ground Sensor Network — dengan pusat kendali (Ground Control System/GCS) secara real-time.\n"
    "\n"
    "Jaringan Sensor IoT Mandiri (Self-Sustainable Ground IoT Network). Node sensor ground-level dipasang di area "
    "prioritas karhutla untuk mendeteksi indikasi kebakaran gambut bawah permukaan yang tidak terjangkau kamera "
    "termal drone akibat kepadatan kanopi. Setiap node dilengkapi: (1) Sensor gas CO/CO\u2082 — smoldering gambut "
    "menghasilkan konsentrasi karbon monoksida 10–100 kali lebih tinggi dari kondisi normal sebelum api muncul di "
    "permukaan, menjadikan sensor gas sebagai sistem early-warning yang jauh lebih sensitif dibanding thermal "
    "imaging untuk deteksi peat fire sub-kanopi; (2) Sensor suhu dan kelembaban gambut — untuk memantau kadar "
    "air muka gambut sebagai indikator kerawanan kebakaran subsurface; serta (3) Modul komunikasi LoRaWAN — "
    "protokol komunikasi nirkabel hemat daya jarak jauh (1–15 km per hop) yang terbukti andal di lingkungan "
    "hutan lebat dengan packet reception rate >90% (LoRa-Mesh, 2025). Node-node ini saling terhubung membentuk "
    "jaringan mesh LoRa lokal, dan data dari gateway LoRa diteruskan ke GCS melalui satellite backhaul "
    "(Iridium SBD atau Starlink) untuk mengatasi ketiadaan sinyal seluler di hutan pedalaman.\n"
    "\n"
    "Sumber Daya Mandiri Node (Self-Sustainable Power Supply). Tantangan utama IoT di hutan terpencil adalah "
    "ketersediaan daya jangka panjang tanpa penggantian baterai yang tidak praktis secara logistik. Forestcue "
    "mengimplementasikan arsitektur Hybrid Batteryless Energy Harvesting yang menggabungkan dua sumber pemanen "
    "energi terbarukan: (a) Thermoelectric Generator (TEG) — memanfaatkan perbedaan suhu (gradien \u0394T = 3–8°C) "
    "antara tanah/batang pohon dan udara ambien melalui efek Seebeck. Modul TEG bersifat solid-state tanpa bagian "
    "bergerak, tahan kelembaban ekstrem hutan tropis, dan memiliki umur teknis >15 tahun (Braz et al., 2021); "
    "serta (b) Sub-Canopy DSSC Solar — sel surya jenis Dye-Sensitized Solar Cells yang sensitif terhadap cahaya "
    "difus intensitas rendah di bawah kanopi pohon, dikombinasikan dengan superkapasitor sebagai penyimpan daya "
    "tahan lama (>500.000 siklus pengisian) (Michalczuk et al., 2022). Kedua sumber dikelola oleh Power "
    "Management IC (PMIC) mikrodaya untuk mengisi superkapasitor dan mengaktifkan duty-cycling deep-sleep "
    "pada SoC LoRaWAN (arus sleep <2 µA), menghasilkan sistem batteryless yang dapat beroperasi >10–15 tahun "
    "tanpa perawatan (Delgado et al., 2020). Arsitektur ini menekan OpEx >70% dibanding sistem berbasis baterai "
    "konvensional dalam jangka 5–10 tahun, memastikan skalabilitas pemasangan massal node sensor di wilayah hutan "
    "skala ribuan hektar.\n"
    "\n"
    "(Gambar 2.2 Arsitektur Ground IoT Sensor Node: TEG + DSSC Solar → PMIC → Superkapasitor → LoRaWAN)\n"
    "\n"
    "Platform GCS dan Dashboard Monitoring. Seluruh data dari VIGIL, BLAZE, dan Ground Sensor Network "
    "dikompilasi pada Ground Control System berbasis data fusion. GCS menampilkan: peta risiko kebakaran real-time "
    "hasil inferensi model XGBoost (Shmuel & Heifetz, 2022), alert otomatis berbasis anomali sensor CO/CO\u2082, "
    "jalur terbang dan status misi VIGIL serta BLAZE, serta prediksi penyebaran api berbasis model CNN-LSTM "
    "(Andrianarivony & Akhloufi, 2024). Dashboard ini terintegrasi dengan sistem SiPongi+ (KLHK) dan data "
    "groundwater level BRGM (SIPALAGA) untuk mengisi gap yang tidak terjangkau sistem monitoring existing."
)

# ============================================================
# EKSEKUSI BATCHUPDATE
# ============================================================
if not target_arsitektur or not target_iot:
    print("\n[ERROR] Satu atau lebih target paragraf tidak ditemukan!")
    if not target_arsitektur:
        print("  - target_arsitektur: NOT FOUND")
    if not target_iot:
        print("  - target_iot: NOT FOUND")
    exit(1)

# Kita perlu memproses dari indeks BESAR ke KECIL
# agar penggantian teks pertama tidak menggeser indeks penggantian kedua
# 
# target_arsitektur: si~10843, ei~11911  (lebih kecil)
# target_iot: si~18902, ei~19813         (lebih besar)
#
# Urutan: ganti target_iot dulu (besar), lalu target_arsitektur (kecil)

update_requests = []

# --- EDIT 1: Ganti paragraf IoT/Platform (yang lebih besar) ---
iot_si = target_iot["si"]
iot_ei = target_iot["ei"] - 1  # exclude trailing newline

update_requests.append({
    "deleteContentRange": {
        "range": {
            "startIndex": iot_si,
            "endIndex": iot_ei
        }
    }
})
update_requests.append({
    "insertText": {
        "location": {"index": iot_si},
        "text": NEW_IOT_SECTION
    }
})

# --- EDIT 2: Ganti paragraf Arsitektur (yang lebih kecil) ---
arsi_si = target_arsitektur["si"]
arsi_ei = target_arsitektur["ei"] - 1  # exclude trailing newline

update_requests.append({
    "deleteContentRange": {
        "range": {
            "startIndex": arsi_si,
            "endIndex": arsi_ei
        }
    }
})
update_requests.append({
    "insertText": {
        "location": {"index": arsi_si},
        "text": NEW_ARSITEKTUR
    }
})

print(f"\n[UPDATING] Sending {len(update_requests)} operations to Google Docs API...")
print(f"  - Edit 1 (IoT/Platform): replace chars {iot_si}–{iot_ei}")
print(f"  - Edit 2 (Arsitektur):   replace chars {arsi_si}–{arsi_ei}")

result = docs_service.documents().batchUpdate(
    documentId=DOC_ID,
    body={"requests": update_requests}
).execute()

print(f"\n[SUCCESS] Document updated!")
print(f"  Replies: {len(result.get('replies', []))} operations applied")
print(f"  Document: https://docs.google.com/document/d/{DOC_ID}/edit")

# ============================================================
# Verifikasi singkat
# ============================================================
print("\n[VERIFY] Reading updated sections...")
doc2 = docs_service.documents().get(documentId=DOC_ID).execute()
for elem in doc2.get("body", {}).get("content", []):
    if "paragraph" not in elem:
        continue
    text = "".join(
        r.get("textRun", {}).get("content", "")
        for r in elem["paragraph"].get("elements", [])
    )
    if "VIGIL" in text and "BLAZE" in text:
        print(f"  ✅ Arsitektur VIGIL & BLAZE: {text[:200]}...")
        break

for elem in doc2.get("body", {}).get("content", []):
    if "paragraph" not in elem:
        continue
    text = "".join(
        r.get("textRun", {}).get("content", "")
        for r in elem["paragraph"].get("elements", [])
    )
    if "Thermoelectric Generator" in text or "TEG" in text and "LoRaWAN" in text:
        print(f"  ✅ IoT TEG+LoRaWAN: {text[:200]}...")
        break
