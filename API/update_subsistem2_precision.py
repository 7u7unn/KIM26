#!/usr/bin/env python3
"""
Refine Subsistem 2 explanation in Google Doc:
- Clarify Dual-Stream YOLOv8 architecture using radiometric Thermal (LWIR) + RGB Visual fusion for fire & smoke detection.
- Explicitly differentiate RGB-D / Depth sensors as dedicated inputs for 3D SLAM spatial mapping & low-altitude obstacle avoidance, not 2D altitude fire detection.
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

target_elem = None
for elem in body:
    if "paragraph" not in elem: continue
    t = "".join(r.get("textRun",{}).get("content","") for r in elem["paragraph"].get("elements",[]))
    if "Subsistem 2, Deteksi Titik Api Real-Time via VIGIL menggunakan YOLOv8" in t:
        target_elem = (elem.get("startIndex"), elem.get("endIndex"), t)
        break

refined_text = "Subsistem 2, Deteksi Titik Api Real-Time via VIGIL menggunakan Dual-Stream YOLOv8. Ketika VIGIL melakukan patroli udara, citra dari kamera thermal radiometrik (LWIR) dan kamera RGB visual diproses secara simultan oleh arsitektur Dual-Stream / Early Fusion YOLOv8 (input 4-channel [R, G, B, Thermal]) yang dijalankan pada unit edge computing onboard. Fusi ini menggabungkan keunggulan kamera thermal dalam menembus asap tipis dan mendeteksi anomali suhu (heat signature) dengan keunggulan kamera RGB dalam mengenali tekstur asap (smoke plume) di siang hari. Sementara itu, sensor RGB-D / Depth dialokasikan secara terpisah untuk fungsi pemetaan 3D spasial dan obstacle avoidance jarak dekat di bawah kanopi hutan, bukan untuk deteksi titik api dari ketinggian. YOLOv8 dipilih karena arsitektur anchor-free yang unggul dalam mendeteksi titik api awal (spot fire) berukuran kecil dengan latensi inferensi rendah (<50 ms) yang kritis untuk respons real-time (Ramadan et al., 2024; Garcia et al., 2022). Modifikasi arsitektur seperti BiFormer attention module dan Wise-IoU loss function lebih lanjut meningkatkan akurasi deteksi objek kecil pada citra gabungan beresolusi tinggi.\n"

if target_elem:
    si, ei, _ = target_elem
    reqs = [
        {'deleteContentRange': {'range': {'startIndex': si, 'endIndex': ei}}},
        {'insertText': {'location': {'index': si}, 'text': refined_text}}
    ]
    svc.documents().batchUpdate(documentId=DOC_ID, body={'requests': reqs}).execute()
    print("Subsistem 2 technical precision refined successfully!")

