#!/usr/bin/env python3
"""
Read BAB 2 + DAFTAR PUSTAKA full content with all indices.
"""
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
        para  = elem["paragraph"]
        style = para.get("paragraphStyle", {}).get("namedStyleType", "?")
        full_text = ""
        for e in para.get("elements", []):
            if "inlineObjectElement" in e:
                obj_id = e["inlineObjectElement"].get("inlineObjectId", "?")
                full_text += f"[IMAGE:{obj_id}]"
            elif "textRun" in e:
                full_text += e["textRun"].get("content", "")
        si = elem.get("startIndex", "?")
        ei = elem.get("endIndex", "?")
        text_stripped = full_text.strip()
        paragraphs.append({
            "idx": i, "si": si, "ei": ei, "style": style,
            "text": text_stripped, "has_content": bool(text_stripped)
        })

# Print BAB 2 sections 2.2.x content
# From structure: BAB 2 is at elem 42, BAB 3 is at elem 190
# DAFTAR PUSTAKA is at elem 202

print("=== BAB 2 SECTIONS 2.2.x CONTENT ===")
in_section = False
for p in paragraphs:
    idx = p["idx"]
    # 2.2 starts at idx 60, 2.3 starts at idx 161
    if idx >= 60 and idx < 161 and p["has_content"]:
        print(f"\n[{p['idx']:3}|{p['si']:5}-{p['ei']:5}|{p['style'][:18]:18}]")
        print(p["text"])

print("\n\n=== DAFTAR PUSTAKA (elem 202 onwards to LAMPIRAN at 242) ===")
for p in paragraphs:
    idx = p["idx"]
    if idx >= 202 and idx < 242 and p["has_content"]:
        print(f"\n[{p['idx']:3}|{p['si']:5}-{p['ei']:5}|{p['style'][:18]:18}]")
        print(p["text"])
