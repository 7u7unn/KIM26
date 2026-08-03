#!/usr/bin/env python3
"""
Robust citation audit - manual cross-reference.
Reads ALL text in BAB 1-3 (all styles), extracts citations,
then compares with Daftar Pustaka.
"""
import re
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
        paras.append({"idx": i, "si": si, "ei": ei, "style": style, "text": text})

# ============================================================
# Pisahkan BAB 1-3 dari DAFTAR PUSTAKA dan LAMPIRAN
# ============================================================
in_dafpus = False
in_lampiran = False
body_texts = []
dafpus_entries_raw = []

for p in paras:
    t = p["text"].upper().strip()
    if "DAFTAR PUSTAKA" in t and p["style"] == "HEADING_1":
        in_dafpus = True
        in_lampiran = False
        continue
    if "LAMPIRAN" in t and p["style"] == "HEADING_1":
        in_lampiran = True
        in_dafpus = False
        continue
    if in_dafpus and not in_lampiran and p["text"].strip():
        dafpus_entries_raw.append({"si": p["si"], "ei": p["ei"], "text": p["text"].strip()})
    elif not in_dafpus and not in_lampiran and p["text"].strip():
        body_texts.append(p["text"])

full_body = " ".join(body_texts)
print(f"Total body text length: {len(full_body)} chars")
print(f"Daftar Pustaka entries: {len(dafpus_entries_raw)}")

# ============================================================
# Ekstrak semua in-text citations
# Pola yang umum dalam APA Indonesia:
#   (Cahyono dkk., 2015)
#   (Shmuel & Heifetz, 2022)
#   (World Resources Institute Indonesia, 2024)
#   (Mulyasih dkk., 2022)
# ============================================================

# Ambil semua konten dalam kurung yang mengandung 4 digit tahun
raw_citations = re.findall(r'\(([^()]{3,200}(?:19|20)\d{2}[^()]*)\)', full_body)

# Parse tiap blok kutipan
intext_authors = set()  # set of (author_key, year)
intext_raw_list = []

for block in raw_citations:
    # split by semicolon for multi-citation
    parts = block.split(";")
    for part in parts:
        part = part.strip()
        # Pattern: capture everything before the year
        m = re.search(r'(.+?),?\s*((?:19|20)\d{2})', part)
        if m:
            author_part = m.group(1).strip().rstrip(",").strip()
            year = m.group(2)
            intext_raw_list.append((author_part, year))
            # Simplify: take first word as key
            first_word = author_part.split()[0] if author_part.split() else author_part
            intext_authors.add((first_word, year))

print(f"\nIn-text citation blocks found: {len(raw_citations)}")
print(f"Unique (first_author, year) pairs: {len(intext_authors)}")

print("\n--- All in-text citations (raw) ---")
seen = set()
for author, year in sorted(intext_raw_list, key=lambda x: x[0]):
    key = f"{author} ({year})"
    if key not in seen:
        seen.add(key)
        print(f"  {author} ({year})")

# ============================================================
# Parse Daftar Pustaka - extract first author last name + year
# ============================================================
dafpus_parsed = {}
for entry in dafpus_entries_raw:
    text = entry["text"]
    # APA: LastName, F. A., & ... (Year).
    m = re.match(r'^([A-ZÀ-Ÿa-zà-ÿ\-]+)', text)
    year_m = re.search(r'\(((?:19|20)\d{2})\)', text)
    if m and year_m:
        first_name = m.group(1)
        year = year_m.group(1)
        key = f"{first_name}_{year}"
        dafpus_parsed[key] = entry

print(f"\n--- Daftar Pustaka ({len(dafpus_parsed)} entries) ---")
for key, val in sorted(dafpus_parsed.items()):
    print(f"  [{key}] {val['text'][:90]}")

# ============================================================
# MATCH: untuk setiap dafpus entry, cek apakah first_word muncul di intext
# ============================================================
print("\n" + "="*80)
print("MATCH RESULTS:")
print("="*80)

used_keys = set()
unused_keys = set()

# Build lookup dari intext: (first_word, year)
intext_lookup = {}
for author, year in intext_authors:
    first = author.split()[0].lower()
    if year not in intext_lookup:
        intext_lookup[year] = set()
    intext_lookup[year].add(first)

for dp_key, dp_val in sorted(dafpus_parsed.items()):
    dp_first = dp_key.split("_")[0].lower()
    dp_year = dp_key.split("_")[1]

    # Check if dp_first appears in any intext citation with same year
    matched = False
    if dp_year in intext_lookup:
        for intext_first in intext_lookup[dp_year]:
            if (intext_first[:5] == dp_first[:5] or
                intext_first in dp_first or dp_first in intext_first):
                matched = True
                break

    if matched:
        used_keys.add(dp_key)
        print(f"  ✅ USED    [{dp_key}] {dp_val['text'][:70]}")
    else:
        unused_keys.add(dp_key)
        print(f"  ❌ UNUSED  [{dp_key}] {dp_val['text'][:70]}")

print(f"\nSUMMARY: {len(used_keys)} used, {len(unused_keys)} unused out of {len(dafpus_parsed)} total")
if unused_keys:
    print("\nENTRIES TO DELETE FROM DAFTAR PUSTAKA:")
    for key in sorted(unused_keys):
        e = dafpus_parsed[key]
        print(f"  si={e['si']}, ei={e['ei']}: {e['text'][:80]}")
