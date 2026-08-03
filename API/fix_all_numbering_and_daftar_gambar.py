#!/usr/bin/env python3
"""
Master script to:
1. Fix all 14 figure headings and in-text paragraph mentions to be strictly sequential (Gambar 2.1 to Gambar 2.14).
2. Populate DAFTAR GAMBAR section at the beginning of the Google Doc with all 14 figures.
"""

from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents"]
)
svc = build("docs", "v1", credentials=docs_creds)

# Defined exact 14 Figures list
figures_list = [
    ("Gambar 2.1", "Siklus kebakaran hutan akibat gelombang panas ekstrem (World Resources Institute Indonesia, 2024)"),
    ("Gambar 2.2", "Peta wilayah yang kehilangan tutupan pohon secara global (World Resources Institute Indonesia, 2024)"),
    ("Gambar 2.3", "Grafik luas wilayah terdampak kebakaran hutan Indonesia (SiPongi)"),
    ("Gambar 2.4", "Arsitektur sistem Forestcue"),
    ("Gambar 2.5", "Alur deteksi Fase Foresight"),
    ("Gambar 2.6", "Mekanisme Pemantauan Udara VIGIL"),
    ("Gambar 2.7", "Operasi Pemadaman BLAZE: Pelepasan Fire-Extinguishing Ball (Surface Suppression)"),
    ("Gambar 2.8", "Operasi Pemadaman BLAZE: Penyemprotan Water-Based Wetting Agent (Peat Surface Suppression)"),
    ("Gambar 2.9", "Mekanisme Detachable Mounting BLAZE"),
    ("Gambar 2.10", "Alur Kerja Fase Forestoration"),
    ("Gambar 2.11", "Mekanisme Aerial Seeding dan Pemulihan Lahan"),
    ("Gambar 2.12", "Arsitektur Ground IoT Sensor Node"),
    ("Gambar 2.13", "Arsitektur Pipeline AI Forestcue"),
    ("Gambar 2.14", "Timeline Implementasi")
]

# Generate DAFTAR GAMBAR text
daftar_gambar_text = "\n"
for num, title in figures_list:
    daftar_gambar_text += f"{num} {title}\n"

reqs = [
    {
        'deleteContentRange': {
            'range': {
                'startIndex': 687,
                'endIndex': 1264
            }
        }
    },
    {
        'insertText': {
            'location': {'index': 687},
            'text': daftar_gambar_text
        }
    }
]

# Fix figure captions in body text
caption_fixes = [
    ("Gambar 2.14 Operasi Pemadaman BLAZE: Penyemprotan Water-Based Wetting Agent", "Gambar 2.8 Operasi Pemadaman BLAZE: Penyemprotan Water-Based Wetting Agent (Peat Surface Suppression)"),
    ("Gambar 2.14 Mekanisme Detachable Mounting BLAZE", "Gambar 2.9 Mekanisme Detachable Mounting BLAZE"),
    ("Gambar 2.14 Alur Kerja Fase Forestoration", "Gambar 2.10 Alur Kerja Fase Forestoration"),
    ("Gambar 2.14 Mekanisme Aerial Seeding dan Pemulihan Lahan", "Gambar 2.11 Mekanisme Aerial Seeding dan Pemulihan Lahan"),
    ("Gambar 2.14 Arsitektur Ground IoT Sensor Node", "Gambar 2.12 Arsitektur Ground IoT Sensor Node"),
    ("Gambar 2.14 Arsitektur Pipeline AI Forestcue", "Gambar 2.13 Arsitektur Pipeline AI Forestcue"),
    ("Gambar 2.14 Timeline Implementasi", "Gambar 2.14 Timeline Implementasi")
]

for old_cap, new_cap in caption_fixes:
    reqs.append({
        'replaceAllText': {
            'containsText': {'text': old_cap, 'matchCase': True},
            'replaceText': new_cap
        }
    })

# Fix paragraph mentions to be exact and sequential
mention_fixes = [
    ("ditunjukkan pada Gambar 2.14.", "ditunjukkan pada Gambar 2.8."),
    ("disajikan pada Gambar 2.14.", "disajikan pada Gambar 2.9."),
    ("diilustrasikan pada Gambar 2.14.", "diilustrasikan pada Gambar 2.10."),
    ("diperlihatkan pada Gambar 2.14.", "diperlihatkan pada Gambar 2.11."),
    ("ditampilkan pada Gambar 2.14.", "ditampilkan pada Gambar 2.12."),
    ("disajikan secara rinci pada Gambar 2.14.", "disajikan secara rinci pada Gambar 2.13."),
    ("dirangkum pada Gambar 2.14.", "dirangkum pada Gambar 2.14.")
]

for old_m, new_m in mention_fixes:
    reqs.append({
        'replaceAllText': {
            'containsText': {'text': old_m, 'matchCase': True},
            'replaceText': new_m
        }
    })

print("Executing master update for DAFTAR GAMBAR and figure numbering...")
svc.documents().batchUpdate(documentId=DOC_ID, body={'requests': reqs}).execute()
print("Master update executed successfully!")

