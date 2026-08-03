#!/usr/bin/env python3
"""
Read FULL document content with complete paragraph text — no truncation.
Includes image placement context.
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
print(f"Total elements: {len(body)}\n")
print("="*100)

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
        
        si = elem.get("startIndex","?")
        ei = elem.get("endIndex","?")
        text_stripped = full_text.strip()
        
        if text_stripped:
            print(f"\n[{i:3}|{si:5}-{ei:5}|{style[:18]:18}]")
            print(text_stripped)
    
    elif "table" in elem:
        si = elem.get("startIndex","?")
        ei = elem.get("endIndex","?")
        tbl = elem["table"]
        rows = tbl.get("tableRows", [])
        print(f"\n[{i:3}|{si:5}-{ei:5}|TABLE             ] ({len(rows)} rows)")
        for r_idx, row in enumerate(rows[:3]):  # show first 3 rows of each table
            cells = row.get("tableCells", [])
            row_text = " | ".join(
                "".join(
                    r.get("textRun", {}).get("content", "")
                    for c in cells
                    for p in c.get("content", [])
                    for r in p.get("paragraph", {}).get("elements", [])
                ).strip()
                for c in cells
            )
            if row_text.strip():
                print(f"   Row {r_idx}: {row_text[:150]}")
    
    elif "sectionBreak" in elem:
        si = elem.get("startIndex","?")
        print(f"\n[{i:3}|{si:5}|SECTION_BREAK       ]")
