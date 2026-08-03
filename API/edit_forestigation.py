#!/usr/bin/env python3
"""
Edit Google Doc: Replace paragraph di elem 67 (Forestigation section)
dengan narasi yang diperkuat tentang strategi dua tahap (two-stage suppression).
Menggunakan batchUpdate dengan replaceAllText approach.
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
# TEKS LAMA (yang akan di-replace — harus PERSIS sama dengan di dokumen)
# ============================================================
OLD_TEXT = (
    "Ketika alarm peringatan dini terpicu, UAV pemadam diluncurkan secara otomatis dari homebase terdekat. "
    "Navigasi otonom di lingkungan tanpa sinyal GPS (GPS-denied environment) di bawah kanopi hutan lebat diselesaikan "
    "menggunakan teknologi Sensor Fusion LiDAR-Visual-Inertial SLAM (Simultaneous Localization and Mapping) berbasis "
    "arsitektur Super Odometry (CMU, 2021), di mana drone mendeteksi batang pepohonan sebagai penanda spasial alami. "
    "Untuk prediksi penyebaran api, Forestcue menggunakan model CNN-LSTM Hybrid yang disesuaikan dengan karakteristik "
    "hutan tropis dan lahan gambut Indonesia — menggantikan model Rothermel/FARSITE yang tidak cocok untuk smoldering "
    "peat fire tropis. Hasil prediksi digunakan untuk menentukan prioritas pemadaman sehingga sumber daya drone dapat "
    "difokuskan pada area dengan risiko penyebaran tertinggi. Untuk kebakaran permukaan (surface fire), drone pemadam "
    "meluncurkan Extinguisher Ball berisi bahan pemadam tidak beracun dan menyemprotkan water-based wetting agent ramah "
    "lingkungan untuk memutus rantai reaksi kimia api. Penggunaan water-based wetting agent dipilih untuk meminimalkan "
    "kontaminasi logam berat yang terkandung pada retardant komersial (Schammel et al., 2024). Untuk kebakaran lahan "
    "gambut (peat fire) yang merambat di bawah permukaan tanah pada kedalaman 0,5–2 meter, pemadaman dari udara tidak "
    "efektif. Oleh karena itu, Forestcue mengirimkan koordinat hotspot presisi kepada tim darat (Manggala Agni/Satgas "
    "Karhutla) untuk mengaktifkan sistem pemadaman subsurface water injection yang terbukti membutuhkan 3,81–4,22 L/kg "
    "gambut dan 2 kali lebih efisien dibanding penyemprotan permukaan (UI Research Team, 2022). Menurut Umar dkk. "
    "(2023), sistem pneumatic relatif aman karena memanfaatkan tekanan udara yang dapat diatur. Jika kebakaran meluas, "
    "Homebase akan mengirimkan beberapa drone tambahan yang bekerja kolaboratif."
)

# ============================================================
# TEKS BARU — narasi diperkuat dengan justifikasi two-stage
# ============================================================
NEW_TEXT = (
    "Ketika alarm peringatan dini terpicu, UAV pemadam diluncurkan secara otomatis dari homebase terdekat. "
    "Navigasi otonom di lingkungan tanpa sinyal GPS (GPS-denied environment) di bawah kanopi hutan lebat diselesaikan "
    "menggunakan teknologi Sensor Fusion LiDAR-Visual-Inertial SLAM (Simultaneous Localization and Mapping) berbasis "
    "arsitektur Super Odometry (CMU, 2021), di mana drone mendeteksi batang pepohonan sebagai penanda spasial alami. "
    "Untuk prediksi penyebaran api, Forestcue menggunakan model CNN-LSTM Hybrid yang disesuaikan dengan karakteristik "
    "hutan tropis dan lahan gambut Indonesia — menggantikan model Rothermel/FARSITE yang tidak cocok untuk smoldering "
    "peat fire tropis. Hasil prediksi digunakan untuk menentukan prioritas pemadaman sehingga sumber daya drone dapat "
    "difokuskan pada area dengan risiko penyebaran tertinggi.\n"
    "\n"
    "Fase Forestigation mengadopsi strategi pemadaman dua tahap (two-stage suppression strategy) yang didasarkan pada "
    "karakteristik unik kebakaran lahan gambut, yakni adanya lapisan pembakaran ganda: api vegetasi di permukaan "
    "(surface fire) dan api membara di bawah tanah (subsurface smoldering fire). Pendekatan ini selaras dengan "
    "konsensus literatur manajemen kebakaran gambut yang merekomendasikan intervensi berlapis — memadamkan api "
    "permukaan terlebih dahulu sebelum melakukan penanganan subsurface yang lebih intensif (Harrison et al., 2009; "
    "Page et al., 2002).\n"
    "\n"
    "Pada Tahap Pertama (Surface Suppression), drone pemadam menjatuhkan fire-extinguishing ball berbahan dasar "
    "Mono-Ammonium Phosphate (MAP) untuk memadamkan api vegetasi permukaan pada fase awal (spot fire) sebelum "
    "berkembang menjadi kebakaran besar. Studi eksperimental membuktikan bahwa bola pemadam MAP seberat 0,5 kg "
    "efektif memadamkan api awal pada vegetasi pendek dengan cakupan radius sekitar 1 meter per bola melalui "
    "mekanisme pelepasan dari drone swarm bermekanisme khusus (Aydin et al., 2019). Pemilihan MAP sebagai agen "
    "pemadam didasarkan pada profil keamanan kimianya: berbeda dengan aerial retardants industri konvensional yang "
    "dilaporkan mengandung logam berat beracun (vanadium, kromium, kadmium, timbal) hingga 4–2.880 kali di atas "
    "batas aman air minum EPA (Schammel et al., 2024), MAP tidak mengandung logam berat sebagai bahan aktif. "
    "Meski demikian, karena MAP merupakan sumber fosfor yang dapat memicu eutrofikasi pada ekosistem gambut yang "
    "bersifat ombrotrofik dan miskin nutrisi, pelepasannya dibatasi secara presisi hanya pada titik surface fire "
    "awal. Setelah api permukaan berhasil dikendalikan, drone sprayer menyemprotkan water-based wetting agent "
    "ramah lingkungan untuk memutus rantai reaksi kimia api dan mencegah reignition.\n"
    "\n"
    "Pada Tahap Kedua (Subsurface Intervention), untuk kebakaran lahan gambut yang merambat di bawah permukaan "
    "tanah pada kedalaman 0,5–2 meter, pemadaman dari udara tidak efektif karena api membara (smoldering fire) "
    "tidak memiliki nyala terbuka yang dapat dijangkau bola pemadam. Oleh karena itu, Forestcue mengirimkan "
    "koordinat hotspot presisi kepada tim darat (Manggala Agni/Satgas Karhutla) untuk mengaktifkan sistem "
    "pemadaman subsurface water injection. Metode ini terbukti secara eksperimental mampu memangkas durasi "
    "pemadaman hingga 50% dengan kebutuhan air 3,81–4,22 L/kg gambut — jauh lebih efisien dibandingkan "
    "penyemprotan permukaan konvensional yang membutuhkan volume dua kali lebih besar (Putra et al. / UI "
    "Research Team, 2022). Jika kebakaran meluas, Homebase akan mengirimkan beberapa drone tambahan yang "
    "bekerja kolaboratif untuk memastikan cakupan pemadaman yang menyeluruh."
)

# ============================================================
# Jalankan replaceAllText via batchUpdate
# ============================================================
requests = [
    {
        "replaceAllText": {
            "containsText": {
                "text": OLD_TEXT[:200],  # gunakan substring awal sebagai anchor pencarian
                "matchCase": True
            },
            "replaceText": ""  # akan diisi setelah kita cari indeks yang tepat
        }
    }
]

# Cek dulu apakah teks lama ditemukan
doc = docs_service.documents().get(documentId=DOC_ID).execute()
body_content = doc.get("body", {}).get("content", [])

found = False
target_start = None
target_end   = None

for elem in body_content:
    if "paragraph" not in elem:
        continue
    text = "".join(
        r.get("textRun", {}).get("content", "")
        for r in elem["paragraph"].get("elements", [])
    )
    if "Ketika alarm peringatan dini terpicu" in text and "Navigasi otonom" in text:
        found = True
        target_start = elem.get("startIndex")
        target_end   = elem.get("endIndex") - 1  # exclude trailing newline
        print(f"[FOUND] Target paragraph at index {target_start}–{target_end}")
        print(f"  Length: {target_end - target_start} chars")
        break

if not found:
    print("[ERROR] Target paragraph tidak ditemukan. Periksa teks lama.")
    exit(1)

# ============================================================
# batchUpdate: delete lama + insert baru
# ============================================================
update_requests = [
    # 1. Hapus teks lama (ganti dengan string kosong dulu)
    {
        "deleteContentRange": {
            "range": {
                "startIndex": target_start,
                "endIndex": target_end
            }
        }
    },
    # 2. Insert teks baru di posisi yang sama
    {
        "insertText": {
            "location": {"index": target_start},
            "text": NEW_TEXT
        }
    }
]

print(f"\n[UPDATING] Sending batchUpdate to Google Docs API...")
result = docs_service.documents().batchUpdate(
    documentId=DOC_ID,
    body={"requests": update_requests}
).execute()

print(f"[SUCCESS] Document updated!")
print(f"  Replies: {len(result.get('replies', []))} operations applied")
print(f"  Document: https://docs.google.com/document/d/{DOC_ID}/edit")

# Verifikasi: baca ulang paragraf yang diubah
print("\n[VERIFY] Reading updated paragraph...")
doc2 = docs_service.documents().get(documentId=DOC_ID).execute()
for elem in doc2.get("body", {}).get("content", []):
    if "paragraph" not in elem:
        continue
    text = "".join(
        r.get("textRun", {}).get("content", "")
        for r in elem["paragraph"].get("elements", [])
    )
    if "two-stage suppression strategy" in text or "strategi pemadaman dua tahap" in text:
        print(f"  ✅ New text found: {text[:200]}...")
        break
