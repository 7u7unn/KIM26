#!/usr/bin/env python3
"""
Inspect Gambar 2.6 element structure to understand how to split it.
"""
from google.oauth2 import service_account
from googleapiclient.discovery import build
import json

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents.readonly"]
)
svc = build("docs", "v1", credentials=docs_creds)
doc = svc.documents().get(documentId=DOC_ID).execute()
body = doc.get("body", {}).get("content", [])

# After batch_fix_1, indices may have shifted slightly (replaceAllText changes sizes)
# Re-scan for the merged element
for i, elem in enumerate(body):
    if "paragraph" not in elem:
        continue
    para = elem["paragraph"]
    si = elem.get("startIndex", 0)
    ei = elem.get("endIndex", 0)
    
    for e in para.get("elements", []):
        if "inlineObjectElement" in e:
            obj_id = e["inlineObjectElement"].get("inlineObjectId", "")
            if obj_id == "kix.odx3iqhtcu86":
                print(f"\n=== GAMBAR 2.6 ELEMENT [{i}] si={si} ei={ei} ===")
                print("Full paragraph elements:")
                for j, pe in enumerate(para.get("elements", [])):
                    pe_si = pe.get("startIndex", "?")
                    pe_ei = pe.get("endIndex", "?")
                    if "inlineObjectElement" in pe:
                        print(f"  [{j}] IMAGE:{pe['inlineObjectElement'].get('inlineObjectId')} si={pe.get('startIndex')} ei={pe.get('endIndex')}")
                    elif "textRun" in pe:
                        txt = pe["textRun"].get("content", "")
                        print(f"  [{j}] TEXT: {repr(txt)} si={pe.get('startIndex')} ei={pe.get('endIndex')}")
                print(f"Style: {para.get('paragraphStyle', {}).get('namedStyleType', '?')}")
                break

# Also find Gambar 2.3 context to see what's right before/after
print("\n=== CONTEXT AROUND GAMBAR 2.2 and 2.3 ===")
for i, elem in enumerate(body):
    if "paragraph" not in elem:
        continue
    si = elem.get("startIndex", 0)
    ei = elem.get("endIndex", 0)
    if 8500 <= si <= 9000:
        full_text = ""
        for e in elem["paragraph"].get("elements", []):
            if "inlineObjectElement" in e:
                full_text += f"[IMAGE:{e['inlineObjectElement'].get('inlineObjectId', '?')}]"
            elif "textRun" in e:
                full_text += e["textRun"].get("content", "")
        style = elem["paragraph"].get("paragraphStyle", {}).get("namedStyleType", "?")
        if full_text.strip():
            print(f"  [{i}|{si}-{ei}|{style}] {full_text.strip()[:100]}")

# Find Gambar 2.14 context
print("\n=== CONTEXT AROUND GAMBAR 2.14 ===")
for i, elem in enumerate(body):
    if "paragraph" not in elem:
        continue
    si = elem.get("startIndex", 0)
    ei = elem.get("endIndex", 0)
    if 34200 <= si <= 37000:
        full_text = ""
        for e in elem["paragraph"].get("elements", []):
            if "inlineObjectElement" in e:
                full_text += f"[IMAGE:{e['inlineObjectElement'].get('inlineObjectId', '?')}]"
            elif "textRun" in e:
                full_text += e["textRun"].get("content", "")
        style = elem["paragraph"].get("paragraphStyle", {}).get("namedStyleType", "?")
        if full_text.strip():
            print(f"  [{i}|{si}-{ei}|{style}] {full_text.strip()[:120]}")

# Find blank paragraphs in context
print("\n=== CHECKING BLANK PARAGRAPHS ===")
for i, elem in enumerate(body):
    if "paragraph" not in elem:
        continue
    si = elem.get("startIndex", 0)
    ei = elem.get("endIndex", 0)
    full_text = ""
    for e in elem["paragraph"].get("elements", []):
        if "textRun" in e:
            full_text += e["textRun"].get("content", "")
    if full_text.strip() == "" and (ei - si) <= 2:
        if 31500 <= si <= 35500:
            print(f"  BLANK [{i}|{si}-{ei}] len={ei-si}")
