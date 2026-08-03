#!/usr/bin/env python3
"""Verify BAB 2 after shortening."""
from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents.readonly"]
)
svc = build("docs", "v1", credentials=docs_creds)
doc = svc.documents().get(documentId=DOC_ID).execute()
body = doc.get("body", {}).get("content", [])

paragraphs = []
for i, elem in enumerate(body):
    if "paragraph" in elem:
        para = elem["paragraph"]
        style = para.get("paragraphStyle", {}).get("namedStyleType", "?")
        full_text = "".join(
            e.get("textRun", {}).get("content", "")
            for e in para.get("elements", [])
            if "textRun" in e
        )
        si = elem.get("startIndex")
        ei = elem.get("endIndex")
        paragraphs.append({"idx": i, "si": si, "ei": ei, "style": style, "text": full_text.strip()})

print("=== VERIFIKASI BAB 2 (setelah persingkatan) ===\n")
in_bab2 = False
in_dafpus = False
for p in paragraphs:
    t = p["text"].upper()
    if "BAB 2" in t and p["style"] == "HEADING_1":
        in_bab2 = True
    elif "BAB 3" in t and p["style"] == "HEADING_1":
        in_bab2 = False
    elif "DAFTAR PUSTAKA" in t and p["style"] == "HEADING_1":
        in_dafpus = True
    elif "LAMPIRAN" in t and p["style"] == "HEADING_1":
        in_dafpus = False

    if in_bab2 and p["text"]:
        print(f"[{p['idx']:3}|{p['style'][:14]:14}] {p['text'][:120]}")
    
print("\n\n=== DAFTAR PUSTAKA (verifikasi) ===")
in_dafpus2 = False
for p in paragraphs:
    t = p["text"].upper()
    if "DAFTAR PUSTAKA" in t and p["style"] == "HEADING_1":
        in_dafpus2 = True
    elif in_dafpus2 and ("LAMPIRAN" in t and p["style"] == "HEADING_1"):
        in_dafpus2 = False
    
    if in_dafpus2 and p["text"] and p["style"] != "HEADING_1":
        print(f"  - {p['text'][:100]}")
