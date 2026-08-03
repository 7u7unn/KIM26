#!/usr/bin/env python3
"""
Update Google Doc: Replace all pneumatic dispenser/launcher concepts with release / drop-off mechanism.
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

reqs = [
    {
        'replaceAllText': {
            'containsText': {'text': 'mekanisme pelontar fire-extinguishing ball', 'matchCase': True},
            'replaceText': 'mekanisme pelepasan (release/drop-off mechanism) fire-extinguishing ball'
        }
    },
    {
        'replaceAllText': {
            'containsText': {'text': 'dispenser pneumatik kapsul benih biodegradable', 'matchCase': True},
            'replaceText': 'mekanisme pelepasan (release/drop-off mechanism) kapsul benih biodegradable'
        }
    },
    {
        'replaceAllText': {
            'containsText': {'text': 'sistem pneumatic bertekanan tinggi (Umar et al., 2023)', 'matchCase': True},
            'replaceText': 'mekanisme pelepasan otonom (release/drop-off mechanism) dari udara'
        }
    },
    {
        'replaceAllText': {
            'containsText': {'text': 'sistem kendali dispenser BLAZE Modul Seeder', 'matchCase': True},
            'replaceText': 'sistem kendali mekanisme pelepasan (release/drop-off mechanism) BLAZE Modul Seeder'
        }
    }
]

svc.documents().batchUpdate(documentId=DOC_ID, body={'requests': reqs}).execute()
print("Successfully replaced all pneumatic dispenser concepts with release/drop-off mechanism in Google Doc!")

