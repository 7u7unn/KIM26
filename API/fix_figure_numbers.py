#!/usr/bin/env python3
"""
Fix figure numbering collision.
Current state:
  Gambar 2.1 Siklus... → benar
  Gambar 2.2 Peta...   → benar
  Gambar 2.3 Grafik... → benar
  Gambar 2.4 Arsitektur sistem → benar
  Gambar 2.5 Operasi BLAZE Pelepasan Ball → benar ✓
  Gambar 2.6 Operasi BLAZE Penyemprotan  → benar ✓
  Gambar 2.5 Arsitektur Pipeline AI      → SALAH (harus 2.7)
  Gambar 2.6 Timeline Implementasi       → SALAH (harus 2.8)

Fix: rename Pipeline AI 2.5→2.7, Timeline 2.6→2.8
     tapi harus spesifik pakai keyword lengkap untuk tidak tabrakan.
"""
from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents"]
)
svc = build("docs", "v1", credentials=docs_creds)

# Step 1: fix Pipeline AI label (currently "Gambar 2.5 Arsitektur Pipeline AI Forestcue")
# Step 2: fix Timeline label (currently "Gambar 2.6 Timeline Implementasi")
# Also fix any in-text references in 2.2.5 paragraph ("Gambar 2.7" reference)

requests = []

# Fix Pipeline AI: "Gambar 2.5 Arsitektur Pipeline AI Forestcue" → "Gambar 2.7 Arsitektur Pipeline AI Forestcue"
requests.append({
    "replaceAllText": {
        "containsText": {"text": "Gambar 2.5 Arsitektur Pipeline AI Forestcue", "matchCase": True},
        "replaceText": "Gambar 2.7 Arsitektur Pipeline AI Forestcue"
    }
})

# Fix Timeline: "Gambar 2.6 Timeline Implementasi" → "Gambar 2.8 Timeline Implementasi"
requests.append({
    "replaceAllText": {
        "containsText": {"text": "Gambar 2.6 Timeline Implementasi", "matchCase": True},
        "replaceText": "Gambar 2.8 Timeline Implementasi"
    }
})

# Also fix in-text reference: any "Gambar 2.7" in the narrative for Pipeline AI
# In TEXT_225 we wrote "ditunjukkan pada Gambar 2.7" which should be Gambar 2.7 → already correct now
# But we need to check if the text in 2.2.5 says "Gambar 2.5" instead of "Gambar 2.7"
# Let's just do a targeted replace for the in-text ref inside the 2.2.5 paragraph
# Read current doc to check
doc = svc.documents().get(documentId=DOC_ID).execute()
body = doc.get("body", {}).get("content", [])

paras = []
for i, elem in enumerate(body):
    if "paragraph" in elem:
        para = elem["paragraph"]
        style = para.get("paragraphStyle", {}).get("namedStyleType", "?")
        full_text = "".join(
            e.get("textRun", {}).get("content", "")
            for e in para.get("elements", [])
            if "textRun" in e
        )
        si = elem.get("startIndex")
        ei = elem.get("endIndex")
        paras.append({"idx": i, "si": si, "ei": ei, "style": style, "text": full_text.strip()})

# Find 2.2.5 paragraph content
print("=== Checking current figure labels ===")
for p in paras:
    if "Gambar" in p["text"] and p["style"] in ("HEADING_4", "NORMAL_TEXT"):
        print(f"  [{p['idx']:3}|{p['style'][:12]}] {p['text'][:120]}")

print(f"\nSending {len(requests)} fix requests...")
result = svc.documents().batchUpdate(documentId=DOC_ID, body={"requests": requests}).execute()
print("Done.")
print(f"Replies: {len(result.get('replies', []))}")

# Verify
doc2 = svc.documents().get(documentId=DOC_ID).execute()
body2 = doc2.get("body", {}).get("content", [])
print("\n=== FINAL figure labels ===")
in_lampiran = False
for i, elem in enumerate(body2):
    if "paragraph" in elem:
        para = elem["paragraph"]
        style = para.get("paragraphStyle", {}).get("namedStyleType", "?")
        text = "".join(e.get("textRun", {}).get("content", "") for e in para.get("elements", []) if "textRun" in e).strip()
        if "LAMPIRAN" in text.upper() and style == "HEADING_1":
            in_lampiran = True
        if not in_lampiran and "Gambar" in text and style in ("HEADING_4",):
            print(f"  [{i:3}|{style[:12]}] {text[:120]}")
