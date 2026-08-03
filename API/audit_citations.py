#!/usr/bin/env python3
"""
Audit in-text citations vs Daftar Pustaka.
1. Ekstrak semua kutipan dalam teks (format: Nama dkk., tahun / Nama & Nama, tahun)
2. Ekstrak semua entri di Daftar Pustaka
3. Bandingkan keduanya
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

# Kumpulkan semua paragraf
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

# ============================================================
# 1. Pisahkan teks BAB 1-3 dan DAFTAR PUSTAKA
# ============================================================
body_text_paras = []    # paragraf di BAB 1, 2, 3
dafpus_paras = []       # paragraf di DAFTAR PUSTAKA

in_dafpus = False
in_lampiran = False
for p in paras:
    t = p["text"].upper()
    if "DAFTAR PUSTAKA" in t and p["style"] == "HEADING_1":
        in_dafpus = True
        in_lampiran = False
        continue
    if "LAMPIRAN" in t and p["style"] == "HEADING_1":
        in_lampiran = True
        in_dafpus = False
        continue

    if in_dafpus and not in_lampiran:
        if p["text"]:
            dafpus_paras.append(p)
    elif not in_dafpus and not in_lampiran:
        if p["text"] and p["style"] == "NORMAL_TEXT":
            body_text_paras.append(p)

print(f"Body paragraphs (BAB 1-3): {len(body_text_paras)}")
print(f"Daftar Pustaka entries: {len(dafpus_paras)}")

# ============================================================
# 2. Ekstrak in-text citations dari body
# Pola: (Nama dkk., tahun) atau (Nama & Nama, tahun) atau (Nama, tahun)
# Juga: Nama dkk. (tahun) format
# ============================================================
all_body_text = " ".join(p["text"] for p in body_text_paras)

# Extract everything inside parentheses that looks like a citation
citation_raw = re.findall(r'\(([^)]+(?:\d{4})[^)]*)\)', all_body_text)

# Parse each citation block (may contain multiple refs separated by ;)
cited_keys = set()
for raw in citation_raw:
    # Split by semicolons for multiple citations
    parts = [p.strip() for p in raw.split(";")]
    for part in parts:
        # Extract author last name + year
        # Match: "Nama dkk., 2022" or "Nama & Nama, 2022" or "Nama, 2022"
        m = re.match(r'^([A-ZÀ-Ÿa-zà-ÿ\s\-]+?)(?:\s+dkk\.?|(?:\s*&\s*[A-ZÀ-Ÿa-zà-ÿ\s\-]+?))?,?\s*(\d{4})', part.strip())
        if m:
            author = m.group(1).strip().rstrip(",").strip()
            year = m.group(2)
            key = f"{author}_{year}"
            cited_keys.add(key)

# Also look for "Nama dkk. (tahun)" pattern (outside parentheses)
for match in re.finditer(r'([A-ZÀ-Ÿ][a-zà-ÿ]+(?:\s+dkk\.?)?)\s+\((\d{4})\)', all_body_text):
    author = match.group(1).strip()
    year = match.group(2)
    cited_keys.add(f"{author}_{year}")

print(f"\nUnique citation keys found in text: {len(cited_keys)}")

# ============================================================
# 3. Parse Daftar Pustaka entries → extract key (author + year)
# ============================================================
dafpus_entries = {}
for p in dafpus_paras:
    text = p["text"]
    # Format APA: Nama, A., & Nama, B. (tahun). Judul...
    # Extract first author last name + year
    m = re.match(r'^([A-ZÀ-Ÿa-zà-ÿ\-]+(?:,?\s+[A-ZÀ-Ÿ]\.)*).*?\((\d{4})\)', text)
    if m:
        first_word = m.group(1).split(",")[0].strip()  # just last name
        year = m.group(2)
        entry_key = f"{first_word}_{year}"
        dafpus_entries[entry_key] = {"text": text, "si": p["si"], "ei": p["ei"]}

print(f"Daftar Pustaka entries parsed: {len(dafpus_entries)}")

# ============================================================
# 4. Cross-reference
# ============================================================
print("\n" + "="*80)
print("DAFTAR PUSTAKA ENTRIES:")
for key, val in sorted(dafpus_entries.items()):
    print(f"  [{key}]")
    print(f"    {val['text'][:100]}")

print("\n" + "="*80)
print("IN-TEXT CITATION KEYS:")
for k in sorted(cited_keys):
    print(f"  {k}")

# ============================================================
# 5. Find unused references
# ============================================================
print("\n" + "="*80)
print("MATCHING ANALYSIS:")
used_dafpus = set()
for cite_key in cited_keys:
    cite_author = cite_key.rsplit("_", 1)[0].lower()
    cite_year = cite_key.rsplit("_", 1)[1]
    for dp_key, dp_val in dafpus_entries.items():
        dp_author = dp_key.rsplit("_", 1)[0].lower()
        dp_year = dp_key.rsplit("_", 1)[1]
        # Match if last name similar and year matches
        if dp_year == cite_year and (
            cite_author in dp_author or dp_author in cite_author or
            dp_author[:5] == cite_author[:5]
        ):
            used_dafpus.add(dp_key)

unused_dafpus = set(dafpus_entries.keys()) - used_dafpus
print(f"\nMatched dafpus entries: {len(used_dafpus)}")
print(f"Unmatched/potentially unused dafpus entries: {len(unused_dafpus)}")
if unused_dafpus:
    print("\nPOTENTIALLY UNUSED:")
    for key in sorted(unused_dafpus):
        print(f"  [{key}] {dafpus_entries[key]['text'][:100]}")
