#!/usr/bin/env python3
"""
Read BAB 2 content from the document — full text without truncation.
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
print("="*100)

# Collect all text with indices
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
                "idx": i,
                "si": si,
                "ei": ei,
                "style": style,
                "text": text_stripped
            })

# Find BAB 2 start and BAB 3 start
bab2_start = None
bab3_start = None
for j, p in enumerate(paragraphs):
    t = p["text"].upper()
    if bab2_start is None and ("BAB 2" in t or "BAB II" in t) and ("GAGASAN" in t or "TINJAUAN" in t or p["style"] in ("HEADING_1",)):
        bab2_start = j
    elif bab2_start is not None and bab3_start is None:
        if ("BAB 3" in t or "BAB III" in t) and p["style"] in ("HEADING_1", "HEADING_2", "TITLE"):
            bab3_start = j
            break
        elif ("BAB III" in t or "BAB 3" in t):
            bab3_start = j
            break

print(f"BAB 2 starts at paragraph index: {bab2_start}")
print(f"BAB 3 starts at paragraph index: {bab3_start}")
print()

if bab2_start is not None:
    end = bab3_start if bab3_start else len(paragraphs)
    for p in paragraphs[bab2_start:end]:
        print(f"\n[{p['idx']:3}|{p['si']:5}-{p['ei']:5}|{p['style'][:18]:18}]")
        print(p["text"])
