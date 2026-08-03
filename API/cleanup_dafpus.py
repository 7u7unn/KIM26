#!/usr/bin/env python3
"""
Delete unused references from Daftar Pustaka:
- Garcia (2022)
- Page (2002)
- Umar (2023)
- Widiatmoko (2022)

Also check if Kissinger (2021) is in body but NOT in dafpus (BAB 1 uses it).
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

# Find DAFTAR PUSTAKA and LAMPIRAN heading indices
dafpus_idx = None
lampiran_idx = None
for p in paras:
    t = p["text"].upper().strip()
    if dafpus_idx is None and "DAFTAR PUSTAKA" in t and p["style"] == "HEADING_1":
        dafpus_idx = p["idx"]
    if lampiran_idx is None and p["idx"] > (dafpus_idx or 0) and "LAMPIRAN" in t and p["style"] in ("HEADING_1","HEADING_2"):
        lampiran_idx = p["idx"]

print(f"DAFTAR PUSTAKA at elem {dafpus_idx}, LAMPIRAN at elem {lampiran_idx}")

# Collect dafpus entries
dafpus_entries = []
for p in paras:
    if dafpus_idx is not None and lampiran_idx is not None:
        if p["idx"] > dafpus_idx and p["idx"] < lampiran_idx and p["text"]:
            dafpus_entries.append(p)

print(f"Dafpus entries found: {len(dafpus_entries)}")
for e in dafpus_entries:
    print(f"  [{e['idx']:3}|si={e['si']:6}] {e['text'][:90]}")

# ============================================================
# Identify entries to DELETE (not cited in body)
# ============================================================
to_delete_keywords = [
    ("Garcia", "2022"),
    ("Page", "2002"),
    ("Umar", "2023"),
    ("Widiatmoko", "2022"),
]

entries_to_delete = []
for author, year in to_delete_keywords:
    for e in dafpus_entries:
        if author in e["text"] and year in e["text"]:
            entries_to_delete.append(e)
            print(f"\n[TO DELETE] {author} ({year}): si={e['si']}, ei={e['ei']}")
            print(f"  Text: {e['text'][:100]}")
            break

# Also check if there are any citations in body NOT in dafpus
# Collect all text from body (BAB 1 to before DAFTAR PUSTAKA)
bab1_idx = None
for p in paras:
    if bab1_idx is None and "BAB 1" in p["text"].upper() and p["style"] == "HEADING_1":
        bab1_idx = p["idx"]

body_text = " ".join(
    p["text"] for p in paras
    if bab1_idx and dafpus_idx and p["idx"] >= bab1_idx and p["idx"] < dafpus_idx
)

# Check Kissinger and Saharjo (old refs from BAB 1 original)
check_not_in_dafpus = ["Kissinger", "Saharjo", "Anhar", "Badan Nasional"]
print("\n\n=== Checking citations in body NOT in Dafpus ===")
for keyword in check_not_in_dafpus:
    in_body = keyword in body_text
    in_dafpus = any(keyword in e["text"] for e in dafpus_entries)
    status = "⚠️ IN BODY BUT NOT IN DAFPUS" if (in_body and not in_dafpus) else ("not in body" if not in_body else "ok - in both")
    print(f"  {keyword}: body={in_body}, dafpus={in_dafpus} → {status}")

# ============================================================
# DELETE unused entries (from largest si to smallest)
# ============================================================
entries_to_delete.sort(key=lambda x: x["si"], reverse=True)

requests = []
for e in entries_to_delete:
    si = e["si"]
    ei = e["ei"] - 1  # exclude trailing newline
    if si < ei:
        requests.append({
            "deleteContentRange": {
                "range": {"startIndex": si, "endIndex": ei}
            }
        })

print(f"\n\n[DELETE] Sending {len(requests)} delete operations...")
if requests:
    result = svc.documents().batchUpdate(
        documentId=DOC_ID,
        body={"requests": requests}
    ).execute()
    print(f"[DELETE] Done. {len(result.get('replies', []))} replies.")

# ============================================================
# Verify final Daftar Pustaka
# ============================================================
print("\n=== FINAL DAFTAR PUSTAKA (after cleanup) ===")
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
        ei = elem.get("endIndex")
        paras2.append({"idx": i, "si": si, "ei": ei, "style": style, "text": text.strip()})

in_dp = False
count = 0
for p in paras2:
    t = p["text"].upper()
    if "DAFTAR PUSTAKA" in t and p["style"] == "HEADING_1":
        in_dp = True; continue
    if in_dp and "LAMPIRAN" in t and p["style"] in ("HEADING_1","HEADING_2"):
        in_dp = False; break
    if in_dp and p["text"]:
        count += 1
        print(f"  {count:2}. {p['text'][:100]}")

print(f"\nTotal entries: {count}")
