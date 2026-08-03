#!/usr/bin/env python3
"""
BATCH FIX 1: Critical and Important fixes
- Fix 1: Surat Pernyataan AI clause (kritis)
- Fix 2: Lampiran 2 name (penting)
- Fix 3: Remove repetitive opening of 2.2 - replace with direct intro (kritis)
- Fix 4: Fix Gambar 2.11 caption style from HEADING_3 to NORMAL_TEXT (penting)
- Fix 5: Fix Gambar 2.6 merged with 2.5 - split into separate elements
"""
from google.oauth2 import service_account
from googleapiclient.discovery import build
import time

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents"]
)
svc = build("docs", "v1", credentials=docs_creds)

# From find_fix_targets.py:
# surat_pernyataan_ai: si=56527, ei=56606
# lampiran2_name: si=54682, ei=54746
# bab22_opening: si=10209, ei=10701
# gambar211_caption: si=25751, ei=25808  (HEADING_3 -> NORMAL_TEXT)
# gambar26_merged: si=17355, ei=17400

requests = []

# ============================================================
# FIX 1: Surat Pernyataan AI clause
# Old: "Tidak dibuat dengan menggunakan kecerdasan buatan/artificial intelligence (AI)"
# New: "Penggunaan kecerdasan buatan/Artificial Intelligence (AI) mengikuti syarat dan 
#       ketentuan yang berlaku sesuai dengan Panduan GenAI Direktorat Pembelajaran 
#       dan Kemahasiswaan (https://s.id/PanduanGenAI)."
# ============================================================
requests.append({
    "replaceAllText": {
        "containsText": {
            "text": "Tidak dibuat dengan menggunakan kecerdasan buatan/artificial intelligence (AI)",
            "matchCase": True
        },
        "replaceText": "Penggunaan kecerdasan buatan/Artificial Intelligence (AI) mengikuti syarat dan ketentuan yang berlaku sesuai dengan Panduan GenAI Direktorat Pembelajaran dan Kemahasiswaan (https://s.id/PanduanGenAI)."
    }
})

# ============================================================
# FIX 2: Lampiran 2 name
# Old: "Lampiran 2. Kontribusi Ketua, Anggota, dan Dosen Pendamping"
# New: "Lampiran 2. Susunan Tim Pengusul dan Pembagian Tugas"
# ============================================================
requests.append({
    "replaceAllText": {
        "containsText": {
            "text": "Lampiran 2. Kontribusi Ketua, Anggota, dan Dosen Pendamping",
            "matchCase": True
        },
        "replaceText": "Lampiran 2. Susunan Tim Pengusul dan Pembagian Tugas"
    }
})

# ============================================================
# FIX 3: Remove repetitive opening paragraph of 2.2
# Replace with a direct, non-repetitive intro to Forestcue
# Old: "Kebakaran hutan tidak hanya merusak lingkungan, tetapi juga mempengaruhi
#       keberlangsungan hidup manusia (Anhar et al., 2022). Oleh karena itu, diperlukan
#       sistem mitigasi yang mampu mendeteksi dan merespons kebakaran secara cepat dan
#       efisien. Forestcue dikembangkan sebagai sistem mitigasi kebakaran hutan berbasis
#       smart technology yang mengintegrasikan Artificial Intelligence (AI) dan Internet
#       of Things (IoT) dalam tiga fase utama, yaitu pencegahan, penanggulangan, dan
#       pemulihan ekosistem."
# New: Direct intro to Forestcue system
# ============================================================
requests.append({
    "replaceAllText": {
        "containsText": {
            "text": "Kebakaran hutan tidak hanya merusak lingkungan, tetapi juga mempengaruhi keberlangsungan hidup manusia (Anhar et al., 2022). Oleh karena itu, diperlukan sistem mitigasi yang mampu mendeteksi dan merespons kebakaran secara cepat dan efisien. Forestcue dikembangkan sebagai sistem mitigasi kebakaran hutan berbasis smart technology yang mengintegrasikan Artificial Intelligence (AI) dan Internet of Things (IoT) dalam tiga fase utama, yaitu pencegahan, penanggulangan, dan pemulihan ekosistem.",
            "matchCase": True
        },
        "replaceText": "Forestcue (Forest Rescue Ecosystem) dikembangkan sebagai respons terhadap keterbatasan sistem mitigasi yang ada — yang selama ini masih bersifat parsial dan tidak terintegrasi dari hulu ke hilir. Sistem ini mengintegrasikan Artificial Intelligence (AI), Internet of Things (IoT), machine learning, GIS, dan teknologi drone dalam satu ekosistem terpadu yang beroperasi melalui tiga fase utama: pencegahan (Foresight), penanggulangan (Forestigation), dan pemulihan ekosistem (Forestoration)."
    }
})

# ============================================================
# FIX 4: Fix Gambar 2.11 caption — change style from HEADING_3 to NORMAL_TEXT
# si=25751, ei=25808
# ============================================================
requests.append({
    "updateParagraphStyle": {
        "range": {
            "startIndex": 25751,
            "endIndex": 25808
        },
        "paragraphStyle": {
            "namedStyleType": "NORMAL_TEXT"
        },
        "fields": "namedStyleType"
    }
})

# ============================================================
# FIX 5: Fix Gambar 2.6 merged with 2.5
# Current element [111] at si=17355, ei=17400:
# "[IMAGE:kix.odx3iqhtcu86]Gambar 2.6 Mekanisme Pemantauan Udara VIGIL"
# Need to split: image into one paragraph, caption into another
# Strategy: replaceAllText won't work for splitting inline objects
# We'll use deleteContentRange + insertText to restructure
# The element currently is: IMAGE + text "Gambar 2.6 Mekanisme Pemantauan Udara VIGIL\n"
# We need to insert a newline BEFORE the text "Gambar 2.6"
# The image occupies si=17355 to some point, then text starts
# We need to find where the text starts after the image
# ============================================================

# We'll handle the Gambar 2.6 fix separately after inspecting the exact structure
# For now, skip it from this batch

print("Executing batch fix 1 with", len(requests), "requests...")

result = svc.documents().batchUpdate(
    documentId=DOC_ID,
    body={"requests": requests}
).execute()

print("Done! Replies:", len(result.get("replies", [])))
for i, reply in enumerate(result.get("replies", [])):
    if reply:
        print(f"  Request {i}: {reply}")
print("\nFix 1 (Surat Pernyataan), Fix 2 (Lampiran 2 name), Fix 3 (2.2 opening), Fix 4 (Gambar 2.11 style) applied.")
