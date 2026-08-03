#!/usr/bin/env python3
"""
Read exact indices of elements that need fixing.
"""
from google.oauth2 import service_account
from googleapiclient.discovery import build
import json

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents.readonly"]
)
svc = build("docs", "v1", credentials=docs_creds)
doc = svc.documents().get(documentId=DOC_ID).execute()
body = doc.get("body", {}).get("content", [])

def get_text(elem):
    if "paragraph" not in elem:
        return ""
    full_text = ""
    for e in elem["paragraph"].get("elements", []):
        if "inlineObjectElement" in e:
            full_text += f"[IMAGE:{e['inlineObjectElement'].get('inlineObjectId','?')}]"
        elif "textRun" in e:
            full_text += e["textRun"].get("content", "")
    return full_text

targets = {}

for i, elem in enumerate(body):
    text = get_text(elem)
    si = elem.get("startIndex", 0)
    ei = elem.get("endIndex", 0)

    if "Tidak dibuat dengan menggunakan kecerdasan buatan" in text:
        targets["surat_pernyataan_ai"] = {"elem_idx": i, "si": si, "ei": ei, "text": text.strip()}

    if "Kebakaran hutan tidak hanya merusak lingkungan, tetapi juga mempengaruhi keberlangsungan hidup manusia" in text:
        targets["bab22_opening"] = {"elem_idx": i, "si": si, "ei": ei, "text": text.strip()}

    if "IMAGE:kix.odx3iqhtcu86" in text:
        targets["gambar26_merged"] = {"elem_idx": i, "si": si, "ei": ei, "text": text.strip()}

    if "IMAGE:kix.tcv0gydjv3wt" in text:
        targets["gambar23_image"] = {"elem_idx": i, "si": si, "ei": ei, "text": text.strip()}

    if "Gambar 2.3 Grafik luas wilayah terdampak" in text and "IMAGE" not in text:
        targets["gambar23_caption"] = {"elem_idx": i, "si": si, "ei": ei, "text": text.strip()}

    if "Gambar 2.11 Mekanisme Aerial Seeding" in text:
        style = elem.get("paragraph", {}).get("paragraphStyle", {}).get("namedStyleType", "?")
        targets["gambar211_caption"] = {"elem_idx": i, "si": si, "ei": ei, "text": text.strip(), "style": style}

    if "IMAGE:kix.3kbgqbeh8371" in text:
        targets["gambar214_image"] = {"elem_idx": i, "si": si, "ei": ei, "text": text.strip()}

    if "Gambar 2.14 Timeline Implementasi" in text and "IMAGE" not in text:
        targets["gambar214_caption"] = {"elem_idx": i, "si": si, "ei": ei, "text": text.strip()}

    if text.strip() == "" and si and ei and (ei - si) <= 3:
        if 32600 <= si <= 32800:
            targets["blank_para_192"] = {"elem_idx": i, "si": si, "ei": ei}
        if 34900 <= si <= 35100:
            targets["blank_para_208"] = {"elem_idx": i, "si": si, "ei": ei}

    if "Lampiran 2. Kontribusi Ketua" in text:
        targets["lampiran2_name"] = {"elem_idx": i, "si": si, "ei": ei, "text": text.strip()}

    if "Implementasi Forestcue dilakukan secara bertahap" in text:
        targets["bab24_intro"] = {"elem_idx": i, "si": si, "ei": ei, "text": text.strip()[:80]}

    if "Untuk mewujudkan Forestcue sebagai solusi mitigasi" in text:
        targets["bab24_for_5_steps"] = {"elem_idx": i, "si": si, "ei": ei, "text": text.strip()[:80]}

    if "Setelah sistem terbukti efektif" in text:
        targets["bab24_last_section_text"] = {"elem_idx": i, "si": si, "ei": ei, "text": text.strip()[:80]}

    if "DAFTAR GAMBAR" in text and len(text.strip()) < 20:
        targets["daftar_gambar_heading"] = {"elem_idx": i, "si": si, "ei": ei, "text": text.strip()}

    if "Seluruh proses sistem Forestcue berbasis pengumpulan" in text:
        targets["bab22_second_para"] = {"elem_idx": i, "si": si, "ei": ei, "text": text.strip()[:80]}

print(json.dumps(targets, indent=2, ensure_ascii=False))
