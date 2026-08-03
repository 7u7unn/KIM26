#!/usr/bin/env python3
"""
Read FULL document content — all paragraphs with full text, images, and inline objects.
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

print(f"Document Title: {doc.get('title', 'N/A')}")
print(f"Total elements: {len(body)}\n")
print("="*100)

for i, elem in enumerate(body):
    # Check for inline images
    if "paragraph" in elem:
        para  = elem["paragraph"]
        style = para.get("paragraphStyle", {}).get("namedStyleType", "?")
        
        # Check for images in elements
        has_image = False
        full_text = ""
        for e in para.get("elements", []):
            if "inlineObjectElement" in e:
                obj_id = e["inlineObjectElement"].get("inlineObjectId", "?")
                has_image = True
                full_text += f"[IMAGE:{obj_id}]"
            elif "textRun" in e:
                full_text += e["textRun"].get("content", "")
        
        si = elem.get("startIndex","?")
        ei = elem.get("endIndex","?")
        text_stripped = full_text.strip()
        
        if text_stripped:
            print(f"[{i:3}|{si:5}-{ei:5}|{style[:18]:18}] {text_stripped[:200]}")
    
    elif "table" in elem:
        si = elem.get("startIndex","?")
        ei = elem.get("endIndex","?")
        rows = len(elem["table"].get("tableRows", []))
        print(f"[{i:3}|{si:5}-{ei:5}|TABLE{'':13}] Table with {rows} rows")
    
    elif "sectionBreak" in elem:
        si = elem.get("startIndex","?")
        ei = elem.get("endIndex","?")
        print(f"[{i:3}|{si:5}-{ei:5}|SECTION_BREAK       ]")

print("\n\n--- INLINE OBJECTS (Images) ---")
inline_objects = doc.get("inlineObjects", {})
for obj_id, obj in inline_objects.items():
    props = obj.get("inlineObjectProperties", {}).get("embeddedObject", {})
    title = props.get("title", "no title")
    desc = props.get("description", "no desc")
    size = props.get("size", {})
    h = size.get("height", {}).get("magnitude", 0)
    w = size.get("width", {}).get("magnitude", 0)
    print(f"  ID={obj_id} | title='{title}' | desc='{desc}' | size={w:.0f}x{h:.0f}pt")
