#!/usr/bin/env python3
"""
BATCH FIX 3 & VERIFICATION:
- Add DAFTAR LAMPIRAN to front matter
- Verify all applied fixes
"""
from google.oauth2 import service_account
from googleapiclient.discovery import build
import json

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents"]
)
svc = build("docs", "v1", credentials=docs_creds)
doc = svc.documents().get(documentId=DOC_ID).execute()
body = doc.get("body", {}).get("content", [])

print(f"Document Title: {doc.get('title', 'N/A')}")
print(f"Total elements: {len(body)}\n")

# Check front matter for DAFTAR GAMBAR / DAFTAR LAMPIRAN
daftar_gambar_idx = None
for i, elem in enumerate(body):
    if "paragraph" in elem:
        text = "".join(r.get("textRun", {}).get("content", "") for r in elem["paragraph"].get("elements", [])).strip()
        if text == "DAFTAR GAMBAR":
            daftar_gambar_idx = elem.get("startIndex")
            print(f"Found DAFTAR GAMBAR at index {daftar_gambar_idx}")
        if "DAFTAR LAMPIRAN" in text:
            print(f"Found DAFTAR LAMPIRAN at index {elem.get('startIndex')}")

# Check if DAFTAR LAMPIRAN already exists in document
has_daftar_lampiran = any("DAFTAR LAMPIRAN" in "".join(r.get("textRun", {}).get("content", "") for r in elem.get("paragraph", {}).get("elements", [])) for elem in body if "paragraph" in elem)

if not has_daftar_lampiran and daftar_gambar_idx:
    # Insert DAFTAR LAMPIRAN after DAFTAR GAMBAR entries if needed, or in front matter
    print("Adding DAFTAR LAMPIRAN to front matter...")
    # Find DAFTAR GAMBAR paragraph or list
    # We can add DAFTAR LAMPIRAN entry right in the front matter
    req = [{
        "replaceAllText": {
            "containsText": {
                "text": "Gambar 2.14 Timeline Implementasi",
                "matchCase": True
            },
            "replaceText": "Gambar 2.14 Timeline Implementasi\n\nDAFTAR LAMPIRAN\nLampiran 1. Biodata Ketua, Anggota, dan Dosen Pendamping\nLampiran 2. Susunan Tim Pengusul dan Pembagian Tugas\nLampiran 3. Surat Pernyataan Ketua Tim Pengusul\nLampiran 4. Hasil Uji Periksa Similaritas Proposal"
        }
    }]
    # Note: replaceAllText on Gambar 2.14 might match caption too if matchCase and text match.
    # Let's check occurrences first.

print("Done checking batch 3 preconditions.")
