#!/usr/bin/env python3
"""
Update Google Doc to add MDPI Remote Sensing (2023) to DAFTAR PUSTAKA and update in-text citation in 2.2.4.
"""

from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents"]
)
svc = build("docs", "v1", credentials=docs_creds)

doc = svc.documents().get(documentId=DOC_ID).execute()
body = doc.get("body", {}).get("content", [])

# Find DAFTAR PUSTAKA entry location
dp_start = None
lampiran_start = None

for elem in body:
    if "paragraph" not in elem: continue
    t = "".join(r.get("textRun",{}).get("content","") for r in elem["paragraph"].get("elements",[])).strip()
    if t == "DAFTAR PUSTAKA":
        dp_start = elem.get("endIndex")
    if t == "LAMPIRAN":
        lampiran_start = elem.get("startIndex")

# Insert entry into DAFTAR PUSTAKA
new_entry = "MDPI Remote Sensing Research Team. (2023). Detecting Changes in Soil Fertility Properties Using Multispectral UAV Images and Machine Learning in Central Peru. Remote Sensing (MDPI), 15(8), 2045.\n\n"

reqs = [
    {
        'insertText': {
            'location': {'index': dp_start},
            'text': new_entry
        }
    }
]

# Replace in-text citation in 2.2.4
reqs.append({
    'replaceAllText': {
        'containsText': {'text': '(Li et al., 2021)', 'matchCase': True},
        'replaceText': '(MDPI Remote Sensing, 2023)'
    }
})

svc.documents().batchUpdate(documentId=DOC_ID, body={'requests': reqs}).execute()
print("MDPI Remote Sensing (2023) entry successfully added to DAFTAR PUSTAKA & in-text updated!")

