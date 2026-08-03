#!/usr/bin/env python3
"""
Insert natural paragraph mention sentences right before each figure caption in the Google Doc.
"""

from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents"]
)
svc = build("docs", "v1", credentials=docs_creds)

def get_doc():
    return svc.documents().get(documentId=DOC_ID).execute()

doc = get_doc()
body = doc.get("body", {}).get("content", [])

mentions_map = [
    ("Gambar 2.1 Siklus kebakaran", "Siklus berulang peningkatan risiko kebakaran hutan akibat gelombang panas ekstrem dan umpan balik perubahan iklim disajikan pada Gambar 2.1.\n"),
    ("Gambar 2.2 Peta wilayah", "Sebaran geografis wilayah yang mengalami kehilangan tutupan pohon secara global dapat dilihat pada Gambar 2.2.\n"),
    ("Gambar 2.3 Grafik luas", "Dinamika fluktuasi dan eskalasi luas wilayah terdampak kebakaran hutan dan lahan di Indonesia ditunjukkan pada grafik Gambar 2.3.\n"),
    ("Gambar 2.4 Arsitektur sistem", "Arsitektur terintegrasi ekosistem Forestcue yang mensinergikan wahana udara VIGIL, BLAZE, jaringan sensor tanah, dan pusat kendali disajikan secara skematis pada Gambar 2.4.\n"),
    ("Gambar 2.5 Alur deteksi", "Alur kerja deteksi dini proaktif dan analisis risiko pada Fase Foresight dirangkum pada Gambar 2.5.\n"),
    ("Gambar 2.6 Mekanisme Pemantauan", "Mekanisme pemantauan kawasan hutan dan rute patroli otonom oleh drone VIGIL diilustrasikan pada Gambar 2.6.\n"),
    ("Gambar 2.7 Operasi Pemadaman", "Skema operasi pemadaman dua tahap oleh drone BLAZE menggunakan peluncuran ball extinguisher dan water sprayer diperlihatkan pada Gambar 2.7.\n"),
    ("Gambar 2.8 Mekanisme Detachable", "Rancangan detachable mounting mechanism yang memungkinkan pergantian modul pemadam dan modul penyebar benih pada drone BLAZE disajikan pada Gambar 2.8.\n"),
    ("Gambar 2.9 Alur Kerja", "Tahapan sekuensial analisis lahan hingga penetapan rekomendasi spesies pada Fase Forestoration diilustrasikan pada Gambar 2.9.\n"),
    ("Gambar 2.10 Mekanisme Aerial", "Proses penyebaran kapsul seed ball biodegradable untuk pemulihan ekosistem lahan pasca-kebakaran diperlihatkan pada Gambar 2.10.\n"),
    ("Gambar 2.11 Arsitektur Ground", "Skema arsitektur self-sustainable ground IoT sensor node berbasis TEG dan LoRaWAN chain relay ditampilkan pada Gambar 2.11.\n"),
    ("Gambar 2.12 Arsitektur Pipeline", "Pipeline integrasi empat subsistem kecerdasan buatan Forestcue disajikan secara rinci pada Gambar 2.12.\n"),
    ("Gambar 2.13 Timeline", "Tahapan jadwal dan milestone strategis implementasi gagasan Forestcue dirangkum pada Gambar 2.13.\n"),
]

# Find start indices in descending order
insert_ops = []

for key_prefix, mention_text in mentions_map:
    for elem in body:
        if "paragraph" not in elem: continue
        t = "".join(r.get("textRun",{}).get("content","") for r in elem["paragraph"].get("elements",[]))
        if key_prefix in t:
            si = elem.get("startIndex")
            insert_ops.append((si, mention_text, t[:40]))
            break

# Sort descending by startIndex
insert_ops.sort(key=lambda x: x[0], reverse=True)

reqs = []
for si, text_to_insert, caption in insert_ops:
    print(f"Inserting mention for '{caption}' at index {si}...")
    reqs.append({
        'insertText': {
            'location': {'index': si},
            'text': text_to_insert
        }
    })

if reqs:
    svc.documents().batchUpdate(documentId=DOC_ID, body={'requests': reqs}).execute()
    print("All paragraph figure mentions inserted successfully!")

