#!/usr/bin/env python3
"""
Script to fix section 2.2.3 truncation, remove typos ('pAmmoniumaling'),
insert complete Subsurface & Water-based Wetting Agent text,
add 2 distinct image placeholders for BLAZE releasing ball extinguisher and BLAZE spraying water,
and update subsequent figure numbers (Gambar 2.7 to 2.14).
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

print("Scanning for section 2.2.3 elements...")

# Find range from "2.2.3 Fase Forestigation: Penanggulangan Kebakaran" to "2.2.4 Fase Forestoration"
f3_start = None
f4_start = None

for elem in body:
    if "paragraph" not in elem: continue
    t = "".join(r.get("textRun",{}).get("content","") for r in elem["paragraph"].get("elements",[])).strip()
    if "2.2.3 Fase Forestigation: Penanggulangan Kebakaran" in t:
        f3_start = elem.get("startIndex")
    if "2.2.4 Fase Forestoration: Pemulihan Ekosistem Pasca-Kebakaran" in t:
        f4_start = elem.get("startIndex")

print(f"2.2.3 Range: {f3_start} to {f4_start}")

new_223_content = """2.2.3 Fase Forestigation: Penanggulangan Kebakaran

Fase Forestigation mengadopsi strategi pemadaman dua tahap (two-stage suppression strategy) yang didasarkan pada karakteristik unik kebakaran lahan gambut, yakni adanya lapisan pembakaran ganda yaitu api vegetasi di permukaan (surface fire) dan api membara di bawah tanah (subsurface smoldering fire). Pendekatan ini selaras dengan konsensus literatur manajemen kebakaran gambut yang merekomendasikan intervensi berlapis, memadamkan api permukaan terlebih dahulu sebelum melakukan penanganan subsurface yang lebih intensif (Harrison et al., 2009; Page et al., 2002).

Pada Tahap Pertama (Surface Suppression), drone BLAZE menjatuhkan fire-extinguishing ball berbahan dasar Mono-Ammonium Phosphate (MAP) menggunakan mekanisme pelepasan otonom (release/drop-off mechanism) dari udara untuk memadamkan api vegetasi permukaan pada fase awal (spot fire) sebelum berkembang menjadi kebakaran besar. Studi eksperimental membuktikan bahwa bola pemadam MAP seberat 0,5 kg efektif memadamkan api awal pada vegetasi pendek dengan cakupan radius sekitar 1 meter per bola melalui mekanisme pelepasan khusus (Aydin et al., 2019). Pemilihan MAP sebagai agen pemadam didasarkan pada profil keamanan kimianya, berbeda dengan aerial retardants industri konvensional yang dilaporkan mengandung logam berat beracun seperti vanadium, kromium, kadmium, dan timbal hingga 4–2.880 kali di atas batas aman air minum EPA (Schammel et al., 2024).

Skema pelepasan bola pemadam api (fire-extinguishing ball) oleh drone BLAZE pada tahap penanganan api permukaan diilustrasikan pada Gambar 2.7.

Gambar 2.7 Operasi Pemadaman BLAZE: Pelepasan Fire-Extinguishing Ball (Surface Suppression)

Selain pelepasan bola pemadam MAP, drone BLAZE juga dilengkapi tangki cairan dan sistem penyemprotan (sprayer) water-based wetting agent (agen pembasah berbasis air). Penyemprotan cairan pembasah ini dilakukan pada area vegetasi gambut permukaan untuk meresap ke dalam serasah tipis dan memadamkan api permukaan tanpa merusak ekosistem gambut. Penggunaan agen pembasah berbasis air ini meningkatkan efisiensi pembasahan permukaan gambut dan menekan laju penyebaran api sebelum merambat ke bawah permukaan tanah.

Aksi penyemprotan water-based wetting agent oleh drone BLAZE pada area tutupan gambut permukaan ditunjukkan pada Gambar 2.8.

Gambar 2.8 Operasi Pemadaman BLAZE: Penyemprotan Water-Based Wetting Agent (Peat Surface Suppression)

Pada Tahap Kedua (Subsurface Intervention), untuk kebakaran lahan gambut yang merambat di bawah permukaan tanah pada kedalaman 0,5–2 meter (smoldering fire), pemadaman dari udara tidak efektif karena api membara di dalam gambut tidak memiliki nyala terbuka. Oleh karena itu, GCS secara otomatis mentransmisikan titik koordinat lokasi smoldering presisi tinggi (yang terdeteksi dari sensor gas CO/CO₂ tanah dan kamera thermal VIGIL) kepada Tim Satgas Karhutla (petugas darat). Petugas darat kemudian melakukan water injection (injeksi air langsung ke dalam lapisan gambut) menggunakan nosel bertekanan khusus. Metode injeksi air bawah tanah ini terbukti memangkas waktu pemadaman hingga 50% dan jauh lebih hemat air dibandingkan penyemprotan permukaan biasa yang membutuhkan volume dua kali lebih besar (Putra et al., 2022).

Pada fase ini, AI memanfaatkan data lokasi titik api, kondisi medan, dan informasi spasial untuk menentukan jalur tercepat dan paling optimal sehingga pemadaman dapat dilakukan secara lebih efektif dan efisien (Garcia et al., 2022). Jika kebakaran meluas, Homebase akan mengirimkan beberapa drone BLAZE tambahan (coordinated UAV swarm) yang bekerja kolaboratif untuk memastikan cakupan pemadaman yang menyeluruh.

"""

# Also update subsequent figure numbers in remaining document
figure_renumber_map = [
    ("Gambar 2.8 Mekanisme Detachable Mounting BLAZE", "Gambar 2.9 Mekanisme Detachable Mounting BLAZE"),
    ("Gambar 2.9 Alur Kerja Fase Forestoration", "Gambar 2.10 Alur Kerja Fase Forestoration"),
    ("Gambar 2.10 Mekanisme Aerial Seeding dan Pemulihan Lahan", "Gambar 2.11 Mekanisme Aerial Seeding dan Pemulihan Lahan"),
    ("Gambar 2.11 Arsitektur Ground IoT Sensor Node", "Gambar 2.12 Arsitektur Ground IoT Sensor Node"),
    ("Gambar 2.12 Arsitektur Pipeline AI Forestcue", "Gambar 2.13 Arsitektur Pipeline AI Forestcue"),
    ("Gambar 2.13 Timeline Implementasi", "Gambar 2.14 Timeline Implementasi"),
    ("Gambar 2.8", "Gambar 2.9"),
    ("Gambar 2.9", "Gambar 2.10"),
    ("Gambar 2.10", "Gambar 2.11"),
    ("Gambar 2.11", "Gambar 2.12"),
    ("Gambar 2.12", "Gambar 2.13"),
    ("Gambar 2.13", "Gambar 2.14"),
]

reqs = [
    {
        'deleteContentRange': {
            'range': {
                'startIndex': f3_start,
                'endIndex': f4_start
            }
        }
    },
    {
        'insertText': {
            'location': {'index': f3_start},
            'text': new_223_content
        }
    }
]

print("Executing 2.2.3 text reconstruction...")
svc.documents().batchUpdate(documentId=DOC_ID, body={'requests': reqs}).execute()
print("2.2.3 Replaced successfully!")

# Now renumber figures 2.8 -> 2.9, 2.9 -> 2.10, ..., 2.13 -> 2.14
print("Updating subsequent figure numbers...")
renumber_reqs = []
for old_f, new_f in figure_renumber_map:
    renumber_reqs.append({
        'replaceAllText': {
            'containsText': {'text': old_f, 'matchCase': True},
            'replaceText': new_f
        }
    })

svc.documents().batchUpdate(documentId=DOC_ID, body={'requests': renumber_reqs}).execute()
print("Figure renumbering complete!")

