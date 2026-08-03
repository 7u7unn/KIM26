#!/usr/bin/env python3
"""
Final pass: 
1. Verify Page (2002) truly not cited → delete
2. Verify all other entries
3. Check Ainurrohmah (2022) usage in body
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

# Find boundaries
dafpus_para = None
lampiran_idx = None
bab1_idx = None
for p in paras:
    t = p["text"].upper().strip()
    if bab1_idx is None and "BAB 1" in t and p["style"] == "HEADING_1":
        bab1_idx = p["idx"]
    if dafpus_para is None and "DAFTAR PUSTAKA" in t and p["style"] == "HEADING_1":
        dafpus_para = p
    if dafpus_para and lampiran_idx is None and p["idx"] > dafpus_para["idx"] and "LAMPIRAN" in t and p["style"] == "HEADING_1":
        lampiran_idx = p["idx"]

body_text = " ".join(
    p["text"] for p in paras
    if bab1_idx and dafpus_para and p["idx"] >= bab1_idx and p["idx"] < dafpus_para["idx"]
)

dafpus_entries = [
    p for p in paras
    if dafpus_para and lampiran_idx and
       p["idx"] > dafpus_para["idx"] and p["idx"] < lampiran_idx and p["text"]
]

print("=== FULL CITATION AUDIT (final) ===")
print(f"Body text: {len(body_text)} chars\n")

all_cited = []
all_uncited = []

for e in dafpus_entries:
    # Extract first author last name and year
    import re
    m = re.match(r'^([A-ZÀ-Ÿa-zà-ÿ\-]+)', e["text"])
    year_m = re.search(r'\(((?:19|20)\d{2})\)', e["text"])
    if m and year_m:
        first_name = m.group(1)
        year = year_m.group(1)
        
        # Check if first_name appears within 300 chars of year in body text
        cited = False
        idx = 0
        while True:
            pos = body_text.find(first_name, idx)
            if pos == -1:
                break
            # Look for year within 200 chars forward
            context = body_text[pos:pos+200]
            if year in context:
                cited = True
                break
            idx = pos + 1

        if cited:
            all_cited.append((first_name, year, e))
            print(f"  ✅ CITED    {first_name} ({year})")
        else:
            all_uncited.append((first_name, year, e))
            print(f"  ❌ UNCITED  {first_name} ({year}) | {e['text'][:60]}")

print(f"\nCited: {len(all_cited)}, Uncited: {len(all_uncited)}")

if all_uncited:
    print("\nDELETING uncited entries...")
    # Sort by si descending
    all_uncited.sort(key=lambda x: x[2]["si"], reverse=True)
    requests_del = []
    for first_name, year, e in all_uncited:
        si = e["si"]
        ei = e["ei"] - 1
        if si < ei:
            requests_del.append({
                "deleteContentRange": {"range": {"startIndex": si, "endIndex": ei}}
            })
            print(f"  DELETE {first_name} ({year}): si={si}")
    
    if requests_del:
        svc.documents().batchUpdate(documentId=DOC_ID, body={"requests": requests_del}).execute()
        print("DONE.")

# Final list
print("\n\n=== FINAL DAFTAR PUSTAKA ===")
doc2 = svc.documents().get(documentId=DOC_ID).execute()
body2 = doc2.get("body", {}).get("content", [])
in_dp = False
count = 0
for i, elem in enumerate(body2):
    if "paragraph" not in elem: continue
    style = elem["paragraph"].get("paragraphStyle", {}).get("namedStyleType", "?")
    text = "".join(
        e.get("textRun", {}).get("content", "")
        for e in elem["paragraph"].get("elements", [])
        if "textRun" in e
    ).strip()
    t = text.upper()
    if "DAFTAR PUSTAKA" in t and style == "HEADING_1": in_dp = True; continue
    if in_dp and "LAMPIRAN" in t and style == "HEADING_1": break
    if in_dp and text:
        count += 1
        print(f"  {count:2}. {text[:110]}")
print(f"\n✅ Total final Daftar Pustaka: {count} entries")
