#!/usr/bin/env python3
"""
Manual citation audit - print ALL text from BAB 1-3 so we can
see every citation explicitly, then compare with Daftar Pustaka.
"""
from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents.readonly"]
)
svc = build("docs", "v1", credentials=creds)
doc = svc.documents().get(documentId=DOC_ID).execute()
body = doc.get("body", {}).get("content", [])

paras = []
for i, elem in enumerate(body):
    if "paragraph" in elem:
        style = elem["paragraph"].get("paragraphStyle", {}).get("namedStyleType", "?")
        text = "".join(
            e.get("textRun", {}).get("content", "")
            for e in elem["paragraph"].get("elements", [])
            if "textRun" in e
        )
        si = elem.get("startIndex")
        ei = elem.get("endIndex")
        paras.append({"idx": i, "si": si, "ei": ei, "style": style, "text": text.strip()})

in_dafpus = False
in_lampiran = False
body_paras = []
dafpus_paras = []

for p in paras:
    t = p["text"].upper().strip()
    if "DAFTAR PUSTAKA" in t and p["style"] == "HEADING_1":
        in_dafpus = True; in_lampiran = False; continue
    if "LAMPIRAN" in t and p["style"] == "HEADING_1":
        in_lampiran = True; in_dafpus = False; continue
    if in_dafpus and not in_lampiran and p["text"].strip():
        dafpus_paras.append(p)
    elif not in_dafpus and not in_lampiran and p["text"].strip():
        body_paras.append(p)

print("=== ALL BODY TEXT (BAB 1-3) ===")
for p in body_paras:
    if p["text"]:
        print(repr(p["text"]))
print("\n\n=== DAFTAR PUSTAKA ENTRIES ===")
for p in dafpus_paras:
    print(f"  si={p['si']:6} | {p['text'][:100]}")
