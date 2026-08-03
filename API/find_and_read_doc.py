#!/usr/bin/env python3
"""
Step 1: Find the Google Doc by title and read its structure.
Uses drive.json for search, docs.json for content read.
"""

import json
from google.oauth2 import service_account
from googleapiclient.discovery import build

DRIVE_SA  = "/home/jundial/KIM26/API/drive.json"
DOCS_SA   = "/home/jundial/KIM26/API/docs.json"
DOC_TITLE = "Salinan dari Project KRPA_001_109_116"

# --- 1. Cari dokumen via Drive API ---
drive_creds = service_account.Credentials.from_service_account_file(
    DRIVE_SA,
    scopes=["https://www.googleapis.com/auth/drive.readonly"]
)
drive_service = build("drive", "v3", credentials=drive_creds)

results = drive_service.files().list(
    q=f"name='{DOC_TITLE}' and mimeType='application/vnd.google-apps.document' and trashed=false",
    fields="files(id, name, modifiedTime, owners)",
    pageSize=10
).execute()

files = results.get("files", [])

if not files:
    print(f"[ERROR] Tidak ada dokumen dengan judul: '{DOC_TITLE}'")
    print("Coba cek apakah service account sudah di-share ke dokumen tersebut.")
    exit(1)

print(f"[FOUND] {len(files)} dokumen ditemukan:")
for f in files:
    print(f"  - ID : {f['id']}")
    print(f"    Nama: {f['name']}")
    print(f"    Modified: {f.get('modifiedTime','?')}")

doc_id = files[0]["id"]
print(f"\n[USING] Document ID: {doc_id}")

# --- 2. Baca struktur dokumen via Docs API ---
docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA,
    scopes=["https://www.googleapis.com/auth/documents.readonly"]
)
docs_service = build("docs", "v1", credentials=docs_creds)

doc = docs_service.documents().get(documentId=doc_id).execute()

print(f"\n[DOCUMENT] Title: {doc.get('title')}")
print(f"[REVISION] {doc.get('revisionId','?')}")

# Tampilkan heading-level paragraf untuk pemetaan struktur
body = doc.get("body", {}).get("content", [])
print(f"\n[STRUCTURE] Total elements: {len(body)}")
print("\n--- Paragraph Preview (first 60 elements) ---")
count = 0
for elem in body:
    if "paragraph" in elem:
        para = elem["paragraph"]
        style = para.get("paragraphStyle", {}).get("namedStyleType", "NORMAL_TEXT")
        text = "".join(
            r.get("textRun", {}).get("content", "")
            for r in para.get("elements", [])
        ).strip()
        if text:
            print(f"  [{style}] {text[:120]}")
            count += 1
            if count >= 60:
                print("  ... (truncated)")
                break

# Simpan doc_id untuk digunakan script selanjutnya
with open("/home/jundial/KIM26/API/.doc_id", "w") as f:
    f.write(doc_id)
print(f"\n[SAVED] Document ID saved to API/.doc_id")
