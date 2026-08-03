#!/usr/bin/env python3
"""
Insert DAFTAR LAMPIRAN into front matter after DAFTAR GAMBAR list.
"""
from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents"]
)
svc = build("docs", "v1", credentials=docs_creds)

text_to_insert = (
    "\n\nDAFTAR LAMPIRAN\n"
    "Lampiran 1. Biodata Ketua, Anggota, dan Dosen Pendamping\n"
    "Lampiran 2. Susunan Tim Pengusul dan Pembagian Tugas\n"
    "Lampiran 3. Surat Pernyataan Ketua Tim Pengusul\n"
    "Lampiran 4. Hasil Uji Periksa Similaritas Proposal"
)

# Target insertion index: 1518 (right after 'Gambar 2.14 Timeline Implementasi')
reqs = [
    {
        "insertText": {
            "location": {"index": 1518},
            "text": text_to_insert
        }
    },
    {
        "updateParagraphStyle": {
            "range": {
                "startIndex": 1520,
                "endIndex": 1535
            },
            "paragraphStyle": {
                "namedStyleType": "HEADING_1"
            },
            "fields": "namedStyleType"
        }
    }
]

res = svc.documents().batchUpdate(documentId=DOC_ID, body={"requests": reqs}).execute()
print("Successfully inserted DAFTAR LAMPIRAN:", res)
