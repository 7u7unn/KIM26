#!/usr/bin/env python3
"""Read 2.2.1 intro (elem 60-72) and 2.2.4 Forestoration (elem 115-141)."""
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
        paragraphs.append({
            "idx": i, "si": si, "ei": ei, "style": style, "text": full_text.strip()
        })

print("=== 2.2.1 Arsitektur intro (60-72) ===")
for p in paragraphs:
    if p["idx"] >= 60 and p["idx"] < 72 and p["text"]:
        print(f"\n[{p['idx']:3}|{p['si']:5}-{p['ei']:5}|{p['style'][:18]:18}]")
        print(p["text"])

print("\n=== 2.2.4 Fase Forestoration (115-141) ===")
for p in paragraphs:
    if p["idx"] >= 115 and p["idx"] < 141 and p["text"]:
        print(f"\n[{p['idx']:3}|{p['si']:5}-{p['ei']:5}|{p['style'][:18]:18}]")
        print(p["text"])
