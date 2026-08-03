#!/usr/bin/env python3
"""
Script to fix figure captions, renumber sequentially (Gambar 2.1 to 2.13),
insert explicit paragraph mentions, remove redundant AI model paragraph in 2.2.2,
and integrate uncited references.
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

print("Scanning for figure headings and redundant text...")

# 1. Update duplicate captions to correct sequential numbers
replace_captions = [
    ("Gambar 2.4 Foresight, Fase Pemantauan", "Gambar 2.6 Mekanisme Pemantauan Udara VIGIL"),
    ("Gambar 2.5 Forestigation: Release Ball Extinguisher  |  Gambar 2.6 Forestigation: water-based wetting agent", "Gambar 2.7 Operasi Pemadaman BLAZE: Release Ball Extinguisher & Water Sprayer"),
    ("Gambar 2.5 Mekanisme detachable mounting BLAZE", "Gambar 2.8 Mekanisme Detachable Mounting BLAZE"),
    ("Gambar 2.6 Alur kerja Fase Forestoration", "Gambar 2.9 Alur Kerja Fase Forestoration"),
    ("Gambar 2.7 Forestoration, Fase Pemulihan", "Gambar 2.10 Mekanisme Aerial Seeding dan Pemulihan Lahan"),
    ("Gambar 2.8 Arsitektur Ground IoT Sensor Node", "Gambar 2.11 Arsitektur Ground IoT Sensor Node"),
    ("Gambar 2.9 Arsitektur AI Forestcue", "Gambar 2.12 Arsitektur Pipeline AI Forestcue"),
    ("Gambar 2.10 Timeline Implementasi", "Gambar 2.13 Timeline Implementasi"),
]

reqs = []
for old_c, new_c in replace_captions:
    reqs.append({
        'replaceAllText': {
            'containsText': {'text': old_c, 'matchCase': True},
            'replaceText': new_c
        }
    })

# Execute caption renumbering replacements
if reqs:
    svc.documents().batchUpdate(documentId=DOC_ID, body={'requests': reqs}).execute()
    print("Figure captions renumbered successfully!")

