#!/usr/bin/env python3
"""Quick verify of all figure labels and BAB 2 summary."""
from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents.readonly"]
)
svc = build("docs", "v1", credentials=creds)
doc = svc.documents().get(documentId=DOC_ID).execute()
body = doc.get("body", {}).get("content", [])

in_lamp = False
print("=== ALL GAMBAR LABELS (BAB 1-3 only) ===")
for i, elem in enumerate(body):
    if "paragraph" not in elem:
        continue
    style = elem["paragraph"].get("paragraphStyle", {}).get("namedStyleType", "?")
    text = "".join(
        e.get("textRun", {}).get("content", "")
        for e in elem["paragraph"].get("elements", [])
        if "textRun" in e
    ).strip()
    if "LAMPIRAN" in text.upper() and style == "HEADING_1":
        in_lamp = True
    if not in_lamp and "Gambar" in text and style == "HEADING_4":
        print(f"  [{i:3}] {text}")

print("\n=== BAB 2 STRUCTURE SUMMARY ===")
in_bab2 = False
for i, elem in enumerate(body):
    if "paragraph" not in elem:
        continue
    style = elem["paragraph"].get("paragraphStyle", {}).get("namedStyleType", "?")
    text = "".join(
        e.get("textRun", {}).get("content", "")
        for e in elem["paragraph"].get("elements", [])
        if "textRun" in e
    ).strip()
    t = text.upper()
    if "BAB 2" in t and style == "HEADING_1":
        in_bab2 = True
    elif in_bab2 and "BAB 3" in t and style == "HEADING_1":
        in_bab2 = False
    if in_bab2 and style in ("HEADING_1","HEADING_2","HEADING_3","HEADING_4","NORMAL_TEXT") and text:
        prefix = "  " if style == "NORMAL_TEXT" else ""
        print(f"{prefix}[{i:3}|{style[:12]:12}] {text[:100]}")
