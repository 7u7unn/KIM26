#!/usr/bin/env python3
"""
Read FULL document content — all paragraphs with indices.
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

print(f"Total elements: {len(body)}\n")
print("="*80)
for i, elem in enumerate(body):
    if "paragraph" not in elem:
        continue
    para  = elem["paragraph"]
    style = para.get("paragraphStyle", {}).get("namedStyleType", "?")
    text  = "".join(
        r.get("textRun", {}).get("content", "")
        for r in para.get("elements", [])
    )
    si = elem.get("startIndex","?")
    ei = elem.get("endIndex","?")
    text_stripped = text.strip()
    if text_stripped:
        print(f"[{i:3}|{si:5}-{ei:5}|{style[:14]:14}] {text_stripped[:130]}")
