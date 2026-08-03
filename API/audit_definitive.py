#!/usr/bin/env python3
"""
Definitive citation audit. Reads all paragraph text in BAB 1-3
(no style filter), extracts citations manually by keyword matching
against known reference list from Daftar Pustaka.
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

# Identify section boundaries by index
# BAB 1: elem ~23, BAB 2: elem ~42, BAB 3: elem ~131, DAFTAR PUSTAKA: elem ~143
# Find them dynamically
bab1_start = bab2_start = bab3_start = dafpus_start = lampiran_start = None
for p in paras:
    t = p["text"].upper().strip()
    if bab1_start is None and "BAB 1" in t and p["style"] == "HEADING_1":
        bab1_start = p["idx"]
    if bab2_start is None and "BAB 2" in t and p["style"] == "HEADING_1":
        bab2_start = p["idx"]
    if bab3_start is None and "BAB 3" in t and p["style"] == "HEADING_1":
        bab3_start = p["idx"]
    if dafpus_start is None and "DAFTAR PUSTAKA" in t and p["style"] == "HEADING_1":
        dafpus_start = p["idx"]
    if lampiran_start is None and "LAMPIRAN" in t and p["style"] == "HEADING_1":
        lampiran_start = p["idx"]

print(f"BAB 1: elem {bab1_start}, BAB 2: elem {bab2_start}, BAB 3: elem {bab3_start}")
print(f"DAFTAR PUSTAKA: elem {dafpus_start}, LAMPIRAN: elem {lampiran_start}")

# Collect body text (BAB 1 to DAFTAR PUSTAKA)
body_text_parts = []
dafpus_entries = []
for p in paras:
    idx = p["idx"]
    if bab1_start is not None and dafpus_start is not None:
        if idx >= bab1_start and idx < dafpus_start and p["text"]:
            body_text_parts.append(p["text"])
    if dafpus_start is not None and lampiran_start is not None:
        if idx > dafpus_start and idx < lampiran_start and p["text"]:
            dafpus_entries.append({"si": p["si"], "ei": p["ei"], "text": p["text"]})

full_text = " ".join(body_text_parts)
print(f"\nBody text length: {len(full_text)} chars")
print(f"Dafpus entries: {len(dafpus_entries)}")
print(f"\nBody text sample (first 500 chars):\n{full_text[:500]}")

# ============================================================
# Known author keywords from Daftar Pustaka
# Check each if its author name appears in body text
# ============================================================
known_refs = [
    ("Ainurrohmah", "2022"),
    ("Amri", "2024"),
    ("Andrianarivony", "2024"),
    ("Aydin", "2019"),
    ("Braz", "2021"),
    ("Cahyono", "2015"),
    ("Delgado", "2020"),
    ("Enriquez", "2025"),
    ("Firmansyah", "2024"),
    ("Garcia", "2022"),
    ("Harrison", "2009"),
    ("Li", "2021"),
    ("Liu", "2022"),
    ("Michalczuk", "2022"),
    ("Mulyasih", "2022"),
    ("Page", "2002"),
    ("Pasai", "2020"),
    ("Pinem", "2022"),
    ("Rajan", "2026"),
    ("Ramadan", "2024"),
    ("Schammel", "2024"),
    ("Shmuel", "2022"),
    ("Shteto", "2025"),
    ("Syaufina", "2021"),
    ("Triasto", "2019"),
    ("Umar", "2023"),
    ("Widiatmoko", "2022"),
    ("World Resources", "2024"),
    ("Zhao", "2021"),
]

print("\n" + "="*80)
print("CITATION AUDIT:")
print("="*80)

used = []
unused = []

for author, year in known_refs:
    # Check if both author name and year appear in body text
    author_found = author in full_text
    year_nearby = False

    # Check year is near the author name
    idx = full_text.find(author)
    while idx != -1:
        # Look for year within 200 chars of author
        window = full_text[idx:idx+200]
        if year in window:
            year_nearby = True
            break
        idx = full_text.find(author, idx+1)

    is_cited = author_found and year_nearby
    status = "✅ CITED" if is_cited else "❌ NOT CITED"
    print(f"  {status:12} {author} ({year})")
    if is_cited:
        used.append((author, year))
    else:
        unused.append((author, year))

print(f"\nSUMMARY: {len(used)} cited, {len(unused)} not cited")

print("\nNOT CITED (to remove from Daftar Pustaka):")
for author, year in unused:
    print(f"  - {author} ({year})")

# Match unused to dafpus entries
print("\nDAFPUS ENTRIES TO DELETE:")
for author, year in unused:
    for entry in dafpus_entries:
        if author in entry["text"] and year in entry["text"]:
            print(f"  si={entry['si']:6}, ei={entry['ei']:6} | {entry['text'][:80]}")
            break
