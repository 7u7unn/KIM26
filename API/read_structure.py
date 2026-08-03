#!/usr/bin/env python3
"""
Read ALL sections: BAB 1, BAB 2, BAB 3, DAFTAR PUSTAKA with indices.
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

print(f"Document Title: {doc.get('title', 'N/A')}")
print(f"Total elements: {len(body)}")
print("="*100)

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
        if text_stripped:
            paragraphs.append({
                "idx": i, "si": si, "ei": ei, "style": style, "text": text_stripped
            })
    elif "table" in elem:
        si = elem.get("startIndex", "?")
        ei = elem.get("endIndex", "?")
        paragraphs.append({
            "idx": i, "si": si, "ei": ei, "style": "TABLE", "text": "[TABLE]"
        })

# Print all headings to identify structure
print("\n\n=== STRUCTURE (Headings only) ===")
for p in paragraphs:
    if p["style"] in ("HEADING_1", "HEADING_2", "HEADING_3", "HEADING_4", "TITLE"):
        print(f"  [{p['idx']:3}|{p['si']:5}-{p['ei']:5}|{p['style'][:14]:14}] {p['text'][:100]}")

print("\n\n=== BAB 2 FULL CONTENT ===")
in_bab2 = False
for p in paragraphs:
    t = p["text"].upper()
    # detect bab 2 start
    if not in_bab2:
        if ("BAB 2" in t or "BAB II" in t) and p["style"] in ("HEADING_1", "HEADING_2"):
            in_bab2 = True
    # detect bab 3 start -> stop
    elif in_bab2:
        if ("BAB 3" in t or "BAB III" in t) and p["style"] in ("HEADING_1", "HEADING_2"):
            break
    
    if in_bab2:
        print(f"\n[{p['idx']:3}|{p['si']:5}-{p['ei']:5}|{p['style'][:18]:18}]")
        print(p["text"])
