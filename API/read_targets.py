#!/usr/bin/env python3
"""Read full text of specific elements by index range."""
from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents.readonly"]
)
svc  = build("docs", "v1", credentials=docs_creds)
doc  = svc.documents().get(documentId=DOC_ID).execute()
body = doc.get("body", {}).get("content", [])

# Target elements to read in full
targets = [116, 119, 122, 123, 148, 149, 151]

for i, elem in enumerate(body):
    if i not in targets:
        continue
    if "paragraph" not in elem:
        continue
    para  = elem["paragraph"]
    style = para.get("paragraphStyle", {}).get("namedStyleType", "?")
    text  = "".join(r.get("textRun", {}).get("content", "") for r in para.get("elements", []))
    si    = elem.get("startIndex")
    ei    = elem.get("endIndex")
    print(f"\n{'='*70}")
    print(f"[ELEM {i}] start={si} end={ei} style={style}")
    print(f"TEXT:\n{text}")
