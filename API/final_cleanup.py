#!/usr/bin/env python3
"""
Final cleanup:
1. Delete 4 unused entries: Garcia(2022), Page(2002), Umar(2023), Widiatmoko(2022)
2. Handle Kissinger(2021) which is in BAB 1 body but NOT in Dafpus
   → Need to check BAB 1 text and possibly add to dafpus or remove from body
3. Handle Badan Nasional Penanggulangan Bencana (2023) - same situation
"""
from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents"]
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

# Find boundaries - DAFTAR PUSTAKA is HEADING_1, LAMPIRAN after dafpus is also HEADING_1
dafpus_si = dafpus_idx = None
lampiran_after_dafpus_idx = None

for p in paras:
    t = p["text"].upper().strip()
    if dafpus_idx is None and "DAFTAR PUSTAKA" in t and p["style"] == "HEADING_1":
        dafpus_idx = p["idx"]
        dafpus_si = p["si"]
    # Find LAMPIRAN *after* DAFTAR PUSTAKA
    if dafpus_idx is not None and lampiran_after_dafpus_idx is None:
        if p["idx"] > dafpus_idx and "LAMPIRAN" in t and p["style"] == "HEADING_1":
            lampiran_after_dafpus_idx = p["idx"]

print(f"DAFTAR PUSTAKA: elem {dafpus_idx} (si={dafpus_si})")
print(f"LAMPIRAN (after dafpus): elem {lampiran_after_dafpus_idx}")

# Collect dafpus entries
dafpus_entries = []
for p in paras:
    if dafpus_idx is not None and lampiran_after_dafpus_idx is not None:
        if p["idx"] > dafpus_idx and p["idx"] < lampiran_after_dafpus_idx and p["text"]:
            dafpus_entries.append(p)

print(f"Dafpus entries found: {len(dafpus_entries)}")

# Collect body text (BAB 1-3, before DAFTAR PUSTAKA)
bab1_idx = None
for p in paras:
    if bab1_idx is None and "BAB 1" in p["text"].upper() and p["style"] == "HEADING_1":
        bab1_idx = p["idx"]

body_text = " ".join(
    p["text"] for p in paras
    if bab1_idx and dafpus_idx and p["idx"] >= bab1_idx and p["idx"] < dafpus_idx
)

print(f"\nBody text length: {len(body_text)}")

# Show which paragraphs mention Kissinger and BNPB
print("\n=== Paragraphs mentioning Kissinger or BNPB/Badan Nasional ===")
for p in paras:
    if bab1_idx and dafpus_idx and p["idx"] >= bab1_idx and p["idx"] < dafpus_idx:
        if "Kissinger" in p["text"] or "Badan Nasional Penanggulangan" in p["text"]:
            print(f"\n  [{p['idx']:3}|si={p['si']:6}|{p['style'][:12]}]")
            print(f"  {p['text'][:300]}")

# ============================================================
# PLAN:
# Garcia (2022) → NOT in body → DELETE from dafpus
# Page (2002) → check again
# Umar (2023) → NOT in body → DELETE from dafpus
# Widiatmoko (2022) → NOT in body → DELETE from dafpus
# Kissinger (2021) → IN body (BAB 1) but NOT in dafpus → keep in dafpus, need to add
# Badan Nasional (2023) → IN body (BAB 1) but NOT in dafpus → keep, need to add
# ============================================================

# Check Page more carefully
page_in_body = "Page" in body_text and "2002" in body_text
print(f"\n\nPage (2002) in body: {page_in_body}")
# Print context
idx = body_text.find("Page")
while idx != -1:
    print(f"  Context: ...{body_text[max(0,idx-30):idx+50]}...")
    idx = body_text.find("Page", idx+1)

# Garcia check
garcia_in_body = "Garcia" in body_text
print(f"\nGarcia in body: {garcia_in_body}")
if garcia_in_body:
    idx2 = body_text.find("Garcia")
    print(f"  Context: ...{body_text[max(0,idx2-30):idx2+80]}...")

# Umar check
umar_in_body = "Umar" in body_text
print(f"\nUmar in body: {umar_in_body}")

# Widiatmoko check
widi_in_body = "Widiatmoko" in body_text
print(f"\nWidiatmoko in body: {widi_in_body}")

# ============================================================
# DELETE entries confirmed not in body
# ============================================================
confirmed_delete = ["Garcia", "Umar", "Widiatmoko"]  # Page (2002) let's check
# Page appears in BAB 3 - Schammel context may say "Page" for journal page, not Page et al.
# Safe: check explicit "Page dkk" or "Page, S"
page_dkk = "Page dkk" in body_text or "Page, S" in body_text or "(Page" in body_text
print(f"\n'Page dkk/Page, S/(Page' in body: {page_dkk}")

if not page_dkk:
    confirmed_delete.append("Page")

print(f"\nConfirmed to delete: {confirmed_delete}")

entries_to_delete = []
for author in confirmed_delete:
    for e in dafpus_entries:
        if author in e["text"]:
            entries_to_delete.append(e)
            print(f"[DELETE] {author}: si={e['si']}, ei={e['ei']}: {e['text'][:80]}")
            break

entries_to_delete.sort(key=lambda x: x["si"], reverse=True)
requests_del = []
for e in entries_to_delete:
    si = e["si"]
    ei = e["ei"] - 1
    if si < ei:
        requests_del.append({
            "deleteContentRange": {"range": {"startIndex": si, "endIndex": ei}}
        })

if requests_del:
    print(f"\n[DELETE] Sending {len(requests_del)} operations...")
    svc.documents().batchUpdate(documentId=DOC_ID, body={"requests": requests_del}).execute()
    print("[DELETE] Done.")
else:
    print("\n[DELETE] Nothing to delete.")

# ============================================================
# Check what Kissinger reference needs to be added
# ============================================================
print("\n\n=== KISSINGER reference check ===")
print("Kissinger (2021) is in BAB 1 body but NOT in Daftar Pustaka.")
print("Need to ADD: Kissinger, Udiansyah, & Kanti, R. (2021). Buku Ajar Manajemen Hutan Tropika Basah.")

print("\n=== BADAN NASIONAL reference check ===")
print("Checking 'Badan Nasional' citations in body...")
for p in paras:
    if bab1_idx and dafpus_idx and p["idx"] >= bab1_idx and p["idx"] < dafpus_idx:
        if "BNPB" in p["text"] or "Badan Nasional" in p["text"]:
            print(f"  Found in [{p['idx']:3}]: {p['text'][:200]}")
