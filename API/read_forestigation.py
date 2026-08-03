#!/usr/bin/env python3
"""
Read full content of section 2.2.3 Forestigation and nearby paragraphs
to understand exact structure before editing.
"""

from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA,
    scopes=["https://www.googleapis.com/auth/documents.readonly"]
)
docs_service = build("docs", "v1", credentials=docs_creds)
doc = docs_service.documents().get(documentId=DOC_ID).execute()
body = doc.get("body", {}).get("content", [])

# Cari semua elemen dengan index untuk pemetaan akurat
print("=== FULL ELEMENT MAP (index, style, text preview) ===\n")
forestigation_start = None
forestigation_end   = None

for i, elem in enumerate(body):
    if "paragraph" not in elem:
        continue
    para  = elem["paragraph"]
    style = para.get("paragraphStyle", {}).get("namedStyleType", "?")
    text  = "".join(
        r.get("textRun", {}).get("content", "")
        for r in para.get("elements", [])
    ).strip()

    if not text:
        continue

    # Tandai range seksi Forestigation
    if "2.2.3" in text and "Forestigation" in text:
        forestigation_start = i
    if forestigation_start and i > forestigation_start and "2.2.4" in text:
        forestigation_end = i
        break

    # Cetak hanya area sekitar Forestigation (±10 elemen)
    if forestigation_start:
        print(f"[{i:3}] [{style:15}] {text[:120]}")

print(f"\n>>> Forestigation section: elem [{forestigation_start}] to [{forestigation_end}]")

# Tampilkan semua elemen dalam range Forestigation secara penuh
print("\n=== FULL FORESTIGATION SECTION TEXT ===\n")
for i in range(forestigation_start or 0, forestigation_end or len(body)):
    elem = body[i]
    if "paragraph" not in elem:
        continue
    para  = elem["paragraph"]
    style = para.get("paragraphStyle", {}).get("namedStyleType", "?")
    elems = para.get("elements", [])
    text  = "".join(r.get("textRun", {}).get("content", "") for r in elems)

    # Dapatkan startIndex dari paragraf untuk batchUpdate nanti
    start_idx = elem.get("startIndex", "?")
    end_idx   = elem.get("endIndex", "?")
    print(f"[elem {i}] start={start_idx} end={end_idx} style={style}")
    print(f"  TEXT: {text}")
    print()
