#!/usr/bin/env python3
"""
Add 3 new references to Daftar Pustaka (alphabetically sorted):
1. Aydin et al. (2019) - Drones journal
2. Harrison et al. (2009) - Biologist journal
3. Page et al. (2002) - Nature journal
Insert after the last existing reference before Lampiran.
"""

from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents"]
)
svc  = build("docs", "v1", credentials=docs_creds)
doc  = svc.documents().get(documentId=DOC_ID).execute()
body = doc.get("body", {}).get("content", [])

# New references to add (APA 7th edition, validated)
NEW_REFS = [
    "Aydin, B., Selvi, E., Tao, J., & Starek, M. J. (2019). Use of fire-extinguishing balls for a conceptual system of drone-assisted wildfire fighting. Drones, 3(1), 17. https://doi.org/10.3390/drones3010017",
    "Harrison, M. E., Page, S. E., & Limin, S. H. (2009). The global impact of Indonesian forest fires. Biologist, 56(3), 156–163.",
    "Page, S. E., Siegert, F., Rieley, J. O., Boehm, H. D. V., Jaya, A., & Limin, S. (2002). The amount of carbon released from peat and forest fires in Indonesia during 1997. Nature, 420(6911), 61–65. https://doi.org/10.1038/nature01131",
]

# Check which refs already exist
existing_texts = []
for elem in body:
    if "paragraph" not in elem:
        continue
    text = "".join(r.get("textRun", {}).get("content","") for r in elem["paragraph"].get("elements",[]))
    existing_texts.append(text)

all_existing = "\n".join(existing_texts)
refs_to_add = []
for ref in NEW_REFS:
    anchor = ref[:40]
    if anchor in all_existing:
        print(f"[SKIP] Already exists: {ref[:60]}...")
    else:
        refs_to_add.append(ref)
        print(f"[ADD] Will insert: {ref[:70]}...")

if not refs_to_add:
    print("All references already present. Nothing to do.")
    exit(0)

# Find insertion point: end index of "Zhao, S., et al. (2021)" — last ref before LAMPIRAN
# Or more robustly: find the LAMPIRAN heading and insert just before it
lampiran_start = None
for elem in body:
    if "paragraph" not in elem:
        continue
    text = "".join(r.get("textRun","").get("content","") if isinstance(r.get("textRun"), dict) else "" for r in elem["paragraph"].get("elements",[]))
    # Actually get text properly
    text = "".join(
        r.get("textRun", {}).get("content", "")
        for r in elem["paragraph"].get("elements", [])
    )
    if text.strip() == "LAMPIRAN":
        lampiran_start = elem.get("startIndex")
        print(f"[FOUND] LAMPIRAN at index {lampiran_start}")
        break

if lampiran_start is None:
    print("[ERROR] Could not find LAMPIRAN heading")
    exit(1)

# Build the text block to insert (each ref on its own paragraph)
insert_text = "\n".join(refs_to_add) + "\n"

requests = [
    {
        "insertText": {
            "location": {"index": lampiran_start - 1},  # just before LAMPIRAN
            "text": insert_text
        }
    }
]

print(f"\n[UPDATING] Inserting {len(refs_to_add)} new references...")
result = svc.documents().batchUpdate(
    documentId=DOC_ID,
    body={"requests": requests}
).execute()
print(f"[SUCCESS] {len(result.get('replies',[]))} operations applied.")
print(f"  URL: https://docs.google.com/document/d/{DOC_ID}/edit")
