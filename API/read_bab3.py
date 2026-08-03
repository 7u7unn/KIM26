#!/usr/bin/env python3
"""Read BAB 3 full content."""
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

print("=== STRUKTUR DOKUMEN (Headings) ===")
for p in paragraphs:
    if p["style"] in ("HEADING_1", "HEADING_2", "HEADING_3"):
        print(f"  [{p['idx']:3}|{p['si']:5}-{p['ei']:5}|{p['style'][:14]:14}] {p['text'][:100]}")

print("\n\n=== BAB 3 FULL CONTENT ===")
in_bab3 = False
for p in paragraphs:
    t = p["text"].upper()
    if "BAB 3" in t and p["style"] == "HEADING_1":
        in_bab3 = True
    elif in_bab3 and "DAFTAR PUSTAKA" in t and p["style"] == "HEADING_1":
        in_bab3 = False

    if in_bab3 and p["text"]:
        print(f"\n[{p['idx']:3}|{p['si']:5}-{p['ei']:5}|{p['style'][:18]:18}]")
        print(p["text"])
