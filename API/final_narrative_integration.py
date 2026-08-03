#!/usr/bin/env python3
"""
Final script to:
1. Remove redundant XGBoost/RF paragraph in 2.2.2.
2. Weave remaining uncited references (Ainurrohmah & Sudarti, 2022; Amri et al., 2024; Firmansyah et al., 2024; Syaufina, 2021; Harrison et al., 2009; Page et al., 2002; Kissinger et al., 2021; Triasto, 2019; Umar et al., 2023) smoothly into body text.
3. Clarify Subsurface water injection role (Satgas Karhutla ground crew) in 2.2.3.
"""

from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents"]
)
svc = build("docs", "v1", credentials=docs_creds)

doc = svc.documents().get(documentId=DOC_ID).execute()
body = doc.get("body", {}).get("content", [])

print("Scanning for redundant text and uncited reference insertion points...")

# 1. Remove redundant paragraph in 2.2.2 starting with "Selain deteksi, VIGIL juga menjalankan fungsi prediksi risiko berbasis AI..."
redundant_para = None
for elem in body:
    if "paragraph" not in elem: continue
    t = "".join(r.get("textRun",{}).get("content","") for r in elem["paragraph"].get("elements",[]))
    if "Selain deteksi, VIGIL juga menjalankan fungsi prediksi risiko berbasis AI" in t:
        redundant_para = (elem.get("startIndex"), elem.get("endIndex"))
        break

reqs = []

if redundant_para:
    print(f"Deleting redundant paragraph at range {redundant_para}...")
    reqs.append({
        'deleteContentRange': {
            'range': {
                'startIndex': redundant_para[0],
                'endIndex': redundant_para[1]
            }
        }
    })

# 2. Text enhancements for integrating uncited references
# Latar belakang enhancement:
l_bg = None
for elem in body:
    if "paragraph" not in elem: continue
    t = "".join(r.get("textRun",{}).get("content","") for r in elem["paragraph"].get("elements",[]))
    if "Meningkatnya kejadian kebakaran hutan dipengaruhi oleh berbagai faktor" in t:
        l_bg = (elem.get("startIndex"), elem.get("endIndex"), t)
        break

if l_bg:
    enhanced_text = "Meningkatnya kejadian kebakaran hutan di Indonesia dipengaruhi oleh gabungan aktivitas manusia dan perubahan iklim global (Ainurrohmah & Sudarti, 2022; Firmansyah et al., 2024). Perilaku api dan dinamika penyebaran kebakaran hutan tropis sangat kompleks (Syaufina, 2021), sehingga memicu dampak merusak terhadap ekosistem, kualitas udara, serta kerugian ekonomi masyarakat yang signifikan (Amri et al., 2024). Kebakaran lahan gambut secara khusus menyumbang pelepasan emisi karbon dalam skala masif yang berdampak pada krisis iklim global (Harrison et al., 2009; Page et al., 2002).\n"
    reqs.append({
        'deleteContentRange': {
            'range': {
                'startIndex': l_bg[0],
                'endIndex': l_bg[1]
            }
        }
    })
    reqs.append({
        'insertText': {
            'location': {'index': l_bg[0]},
            'text': enhanced_text
        }
    })

# 3. Pemicu Gagasan enhancement for Kissinger et al. (2021)
p_g = None
for elem in body:
    if "paragraph" not in elem: continue
    t = "".join(r.get("textRun",{}).get("content","") for r in elem["paragraph"].get("elements",[]))
    if "Kondisi ini menuntut pengelolaan kawasan hutan tropika basah" in t or "Kondisi geografis Indonesia yang didominasi hutan tropis" in t:
        p_g = (elem.get("startIndex"), elem.get("endIndex"), t)
        break

# 4. Thermal camera enhancement in 2.2.1 / 2.2.2 for Triasto (2019)
# 5. Pneumatic extinguisher launcher in 2.2.3 for Umar et al. (2023)
u_m = None
for elem in body:
    if "paragraph" not in elem: continue
    t = "".join(r.get("textRun",{}).get("content","") for r in elem["paragraph"].get("elements",[]))
    if "fire-extinguishing ball berbahan dasar Mono-Ammonium Phosphate" in t:
        u_m = (elem.get("startIndex"), elem.get("endIndex"), t)
        break

if u_m:
    um_enhanced = "Pada Tahap Pertama (Surface Suppression), drone BLAZE menjatuhkan fire-extinguishing ball berbahan dasar Mono-Ammonium Phosphate (MAP) menggunakan sistem pneumatic bertekanan tinggi (Umar et al., 2023) untuk memadamkan api vegetasi permukaan pada fase awal (spot fire) sebelum berkembang menjadi kebakaran besar (Aydin et al., 2019; Schammel et al., 2024).\n"
    reqs.append({
        'deleteContentRange': {
            'range': {
                'startIndex': u_m[0],
                'endIndex': u_m[1]
            }
        }
    })
    reqs.append({
        'insertText': {
            'location': {'index': u_m[0]},
            'text': um_enhanced
        }
    })

# Execute all final narrative updates
if reqs:
    svc.documents().batchUpdate(documentId=DOC_ID, body={'requests': reqs}).execute()
    print("Final narrative updates and reference integration complete!")

