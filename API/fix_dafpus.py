#!/usr/bin/env python3
"""
Fix issues from previous run:
1. Harrison (2009) was accidentally deleted (because "Page" keyword matched it)
   → Re-add Harrison entry back to Daftar Pustaka
2. Add Kissinger (2021) to Daftar Pustaka - cited in BAB 1
3. Add BNPB (2023) to Daftar Pustaka - cited in BAB 1 as (BNPB, 2023)

Also confirm what was actually deleted.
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

# Find DAFTAR PUSTAKA heading
dafpus_para = None
lampiran_idx = None
for p in paras:
    t = p["text"].upper().strip()
    if dafpus_para is None and "DAFTAR PUSTAKA" in t and p["style"] == "HEADING_1":
        dafpus_para = p
    if dafpus_para and lampiran_idx is None and p["idx"] > dafpus_para["idx"] and "LAMPIRAN" in t and p["style"] == "HEADING_1":
        lampiran_idx = p["idx"]

print("=== CURRENT DAFTAR PUSTAKA ===")
dafpus_entries = []
for p in paras:
    if dafpus_para and lampiran_idx:
        if p["idx"] > dafpus_para["idx"] and p["idx"] < lampiran_idx and p["text"]:
            dafpus_entries.append(p)
            print(f"  {p['text'][:100]}")

print(f"\nTotal current entries: {len(dafpus_entries)}")

# Check which entries are missing
expected = ["Harrison", "Kissinger", "BNPB", "Badan Nasional"]
for kw in expected:
    found = any(kw in e["text"] for e in dafpus_entries)
    print(f"  {kw}: {'✅ present' if found else '❌ MISSING'}")

# ============================================================
# INSERT missing references
# Insert at the end of DAFTAR PUSTAKA heading (ei of heading)
# then they'll be added in alphabetical position - insert in order
# ============================================================

# References to add (in alphabetical order):
# Badan Nasional Penanggulangan Bencana (2023) → B
# Harrison (2009) → H  (was accidentally deleted)
# Kissinger (2021) → K

new_refs = {
    "Harrison": "Harrison, M. E., Page, S. E., & Limin, S. H. (2009). The global impact of Indonesian forest fires. Biologist, 56(3), 156–163.",
    "Kissinger": "Kissinger, Udiansyah, & Kanti, R. (2021). Buku Ajar Manajemen Hutan Tropika Basah. Banjarbaru: CV Bara Utama.",
    "BNPB": "Badan Nasional Penanggulangan Bencana. (2023). Portal Satu Data Bencana Indonesia. Jakarta: BNPB.",
}

missing_refs = {}
for key, ref_text in new_refs.items():
    found = any(key in e["text"] for e in dafpus_entries)
    if not found:
        missing_refs[key] = ref_text
        print(f"\n[ADD] {key}: {ref_text[:80]}")

# Strategy: insert all missing refs after the DAFTAR PUSTAKA heading
# They need to be inserted in the right alphabetical position
# Simplest: insert after heading ei, all at once (from last to first alphabetically)
# 
# Current dafpus starts with: Ainurrohmah, Amri, Andrianarivony, Aydin, Braz, Cahyono...
# BNPB → insert between Aydin and Braz (B before Br)
# Harrison → insert between Garcia (deleted) and Li
# Kissinger → insert between Harrison and Li
#
# Find insert positions by looking at existing entries

def find_insert_position_after(keyword):
    """Find the ei (endIndex) of the last entry whose first letter is <= keyword[0]."""
    for e in dafpus_entries:
        first_char = e["text"][0].upper()
        kw_first = keyword[0].upper()
        if first_char > kw_first:
            # Insert BEFORE this entry
            return e["si"]
    # Insert at the end (before LAMPIRAN)
    return dafpus_entries[-1]["ei"] if dafpus_entries else dafpus_para["ei"]

requests_ins = []

# Insert BNPB (B) - after Aydin, before Braz
# Insert Harrison (H) - after Garcia slot (deleted), before Li
# Insert Kissinger (K) - after Harrison, before Li

# Find positions after latest refresh
# Safest: insert all at once from LARGEST index to SMALLEST
# BNPB: B → after Aydin entry, which is current entry 4
# Harrison: H → after slot where Garcia was (between entry 9 and 10 = Firmansyah and Li now)
# Kissinger: K → after Harrison

# Re-scan entries to find positions
aydin_ei = None
firmansyah_ei = None  # after this, insert Harrison and Kissinger
li_si = None

for e in dafpus_entries:
    if "Aydin" in e["text"]:
        aydin_ei = e["ei"]
    if "Firmansyah" in e["text"]:
        firmansyah_ei = e["ei"]
    if e["text"].startswith("Li,") or e["text"].startswith("Li "):
        li_si = e["si"]

print(f"\nAydin ei: {aydin_ei}")
print(f"Firmansyah ei: {firmansyah_ei}")
print(f"Li si: {li_si}")

# Insert from LARGEST to SMALLEST position
# 1. Harrison + Kissinger after Firmansyah (H, K come after F, before L)
if "Harrison" in missing_refs and firmansyah_ei:
    requests_ins.append({
        "insertText": {
            "location": {"index": firmansyah_ei},
            "text": missing_refs["Kissinger"] + "\n" if "Kissinger" in missing_refs else ""
        }
    })
    requests_ins.append({
        "insertText": {
            "location": {"index": firmansyah_ei},
            "text": missing_refs["Harrison"] + "\n"
        }
    })

# 2. BNPB after Aydin (B comes before Braz)
if "BNPB" in missing_refs and aydin_ei:
    requests_ins.append({
        "insertText": {
            "location": {"index": aydin_ei},
            "text": missing_refs["BNPB"] + "\n"
        }
    })

# Remove empty insertions
requests_ins = [r for r in requests_ins if r["insertText"]["text"].strip()]

print(f"\n[INSERT] Sending {len(requests_ins)} insert operations...")
if requests_ins:
    svc.documents().batchUpdate(documentId=DOC_ID, body={"requests": requests_ins}).execute()
    print("[INSERT] Done.")
else:
    print("[INSERT] Nothing to insert.")

# ============================================================
# Final verification
# ============================================================
print("\n\n=== FINAL DAFTAR PUSTAKA VERIFICATION ===")
doc2 = svc.documents().get(documentId=DOC_ID).execute()
body2 = doc2.get("body", {}).get("content", [])

paras2 = []
for i, elem in enumerate(body2):
    if "paragraph" in elem:
        style = elem["paragraph"].get("paragraphStyle", {}).get("namedStyleType", "?")
        text = "".join(
            e.get("textRun", {}).get("content", "")
            for e in elem["paragraph"].get("elements", [])
            if "textRun" in e
        )
        si = elem.get("startIndex")
        paras2.append({"idx": i, "si": si, "style": style, "text": text.strip()})

in_dp = False
in_lamp = False
count = 0
for p in paras2:
    t = p["text"].upper()
    if "DAFTAR PUSTAKA" in t and p["style"] == "HEADING_1":
        in_dp = True; continue
    if in_dp and "LAMPIRAN" in t and p["style"] == "HEADING_1":
        in_dp = False; in_lamp = True; break
    if in_dp and p["text"]:
        count += 1
        print(f"  {count:2}. {p['text'][:110]}")

print(f"\nTotal final entries: {count}")
