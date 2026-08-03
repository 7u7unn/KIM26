#!/usr/bin/env python3
"""Show all HEADING_4 (figure labels) + full BAB 2 NORMAL_TEXT content."""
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
        has_image = any("inlineObjectElement" in e for e in para.get("elements", []))
        si = elem.get("startIndex")
        ei = elem.get("endIndex")
        paragraphs.append({"idx": i, "si": si, "ei": ei, "style": style,
                           "text": full_text.strip(), "has_image": has_image})

print("=== ALL HEADING_4 (Gambar labels) in BAB 1-3 ===")
stop_at = None
for p in paragraphs:
    if "LAMPIRAN" in p["text"].upper() and p["style"] == "HEADING_1":
        stop_at = p["idx"]
        break
for p in paragraphs:
    if stop_at and p["idx"] >= stop_at:
        break
    if p["style"] == "HEADING_4" and p["text"]:
        print(f"  [{p['idx']:3}|{p['si']:6}|{p['style'][:12]:12}] {p['text']}")

print("\n=== BAB 2 NORMAL_TEXT full content ===")
in_bab2 = False
for p in paragraphs:
    t = p["text"].upper()
    if "BAB 2" in t and p["style"] == "HEADING_1":
        in_bab2 = True
    elif in_bab2 and "BAB 3" in t and p["style"] == "HEADING_1":
        in_bab2 = False
    if in_bab2 and p["style"] == "NORMAL_TEXT" and p["text"] and not p["has_image"]:
        print(f"\n[{p['idx']:3}|{p['si']:6}-{p['ei']:6}]")
        print(p["text"])
