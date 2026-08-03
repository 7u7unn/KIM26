#!/usr/bin/env python3
"""Read current BAB 2 and all figures (HEADING_4) in the document."""
from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents.readonly"]
)
svc = build("docs", "v1", credentials=docs_creds)
doc = svc.documents().get(documentId=DOC_ID).execute()
body = doc.get("body", {}).get("content", [])

paragraphs = []
for i, elem in enumerate(body):
    if "paragraph" in elem:
        para = elem["paragraph"]
        style = para.get("paragraphStyle", {}).get("namedStyleType", "?")
        full_text = "".join(
            e.get("textRun", {}).get("content", "")
            for e in para.get("elements", [])
            if "textRun" in e
        )
        # also check for inline images
        has_image = any("inlineObjectElement" in e for e in para.get("elements", []))
        si = elem.get("startIndex")
        ei = elem.get("endIndex")
        paragraphs.append({
            "idx": i, "si": si, "ei": ei, "style": style,
            "text": full_text.strip(), "has_image": has_image
        })

print("=== ALL HEADINGS (structure) ===")
for p in paragraphs:
    if p["style"] in ("HEADING_1","HEADING_2","HEADING_3","HEADING_4"):
        marker = "[IMG]" if p["has_image"] else ""
        print(f"  [{p['idx']:3}|{p['si']:6}-{p['ei']:6}|{p['style'][:12]:12}] {marker} {p['text'][:110]}")

print("\n\n=== BAB 2 — ALL PARAGRAPHS (with full text) ===")
in_bab2 = False
for p in paragraphs:
    t = p["text"].upper()
    if "BAB 2" in t and p["style"] == "HEADING_1":
        in_bab2 = True
    elif in_bab2 and "BAB 3" in t and p["style"] == "HEADING_1":
        in_bab2 = False
    if in_bab2 and (p["text"] or p["has_image"]):
        img = "[IMG]" if p["has_image"] else ""
        print(f"\n[{p['idx']:3}|{p['si']:6}-{p['ei']:6}|{p['style'][:14]:14}]{img}")
        print(p["text"][:300] if p["text"] else "(image only)")

print("\n\n=== DAFTAR GAMBAR section ===")
in_dg = False
for p in paragraphs:
    t = p["text"].upper()
    if "DAFTAR GAMBAR" in t and p["style"] == "HEADING_1":
        in_dg = True
    elif in_dg and p["style"] == "HEADING_1" and "DAFTAR GAMBAR" not in t:
        in_dg = False
    if in_dg and p["text"]:
        print(f"  [{p['idx']:3}|{p['si']:6}-{p['ei']:6}|{p['style'][:12]:12}] {p['text'][:120]}")
