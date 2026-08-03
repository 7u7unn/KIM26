#!/usr/bin/env python3
"""
Full Alignment Script for Google Doc "Salinan dari Project KRPA_001_109_116".
Ensures 100% consistency across all chapters (Bab 1, Bab 2, Bab 3) regarding:
1. VIGIL sensor roles: Dual-Stream Radiometric Thermal (LWIR) + RGB Visual for YOLOv8 Fire & Smoke Detection; RGB-D Depth & LiDAR for 3D SLAM & Obstacle Avoidance.
2. BLAZE payload roles: LVI SLAM + RGB-D Obstacle Avoidance for GPS-denied flight; Detachable Mounting Mechanism (Suppression vs Seeding release/drop-off mechanism).
3. Forestigation Two-Stage Strategy: Surface (BLAZE MAP Ball + Wetting Agent) vs Subsurface Peat (Satgas Karhutla Ground Crew Water Injection).
4. AI Subsystem Summary in 2.2.5 (YOLOv8 for 2D Fire/Smoke detection; SLAM for 3D Navigation/Obstacle Avoidance).
5. Bab 3 Kesimpulan alignment.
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

print("Scanning elements for top-to-bottom alignment...")

updates = []

# 1. Update Element 64 (2.2.1 - Drone VIGIL description)
vigil_elem = None
for elem in body:
    if "paragraph" not in elem: continue
    t = "".join(r.get("textRun",{}).get("content","") for r in elem["paragraph"].get("elements",[]))
    if "Drone VIGIL (Vigilance Intelligence Aerial Unit) atau" in t:
        vigil_elem = (elem.get("startIndex"), elem.get("endIndex"))
        break

if vigil_elem:
    vigil_text = "Drone VIGIL (Vigilance Intelligence Aerial Unit) berperan sebagai mata dan otak udara dalam sistem Forestcue. VIGIL merupakan drone quadcopter kustom kelas menengah yang dilengkapi muatan ganda: (1) Muatan Deteksi Visual-Termal, berupa kamera thermal radiometrik (LWIR) dan kamera RGB visual yang diproses oleh Dual-Stream YOLOv8 untuk deteksi titik api dan bumbungan asap secara real-time; serta (2) Muatan Navigasi Spasial, berupa sensor RGB-D / Depth dan LiDAR untuk pemetaan spasial 3D dan obstacle avoidance di bawah kanopi hutan lebat (GPS-denied environment). VIGIL bertugas melakukan patroli otonom dan memetakan wilayah rawan kebakaran secara presisi.\n"
    updates.append((vigil_elem[0], vigil_elem[1], vigil_text))

# 2. Update Element 74 (2.2.2 - Foresight intro)
foresight_elem = None
for elem in body:
    if "paragraph" not in elem: continue
    t = "".join(r.get("textRun",{}).get("content","") for r in elem["paragraph"].get("elements",[]))
    if "Pada fase Foresight, VIGIL (Vigilance Intelligence Aerial Unit) melakukan patroli udara" in t:
        foresight_elem = (elem.get("startIndex"), elem.get("endIndex"))
        break

if foresight_elem:
    foresight_text = "Pada fase Foresight, VIGIL melakukan patroli udara berkelanjutan memanfaatkan pemetaan GIS, kamera thermal radiometrik, kamera RGB visual, sensor RGB-D/LiDAR, dan jaringan sensor IoT tanah untuk mendeteksi anomali suhu serta indikasi awal kebakaran secara proaktif.\n"
    updates.append((foresight_elem[0], foresight_elem[1], foresight_text))

# 3. Update Element 161 (2.2.5 - AI Subsystem Summary item for YOLOv8)
yolo_summary_elem = None
for elem in body:
    if "paragraph" not in elem: continue
    t = "".join(r.get("textRun",{}).get("content","") for r in elem["paragraph"].get("elements",[]))
    if "Deteksi Titik Api & Navigasi dengan YOLOv8:" in t:
        yolo_summary_elem = (elem.get("startIndex"), elem.get("endIndex"))
        break

if yolo_summary_elem:
    yolo_summary_text = "Deteksi Titik Api & Asap dengan Dual-Stream YOLOv8: memberikan bounding box real-time titik api awal (spot fire) dan bumbungan asap berbasis fusi citra termal-RGB dengan confidence score tinggi. Latensi inferensi: <50 ms pada edge computing unit onboard. (Navigasi otonom & obstacle avoidance 3D dikendalikan secara dedicated oleh Sensor Fusion LiDAR-Visual-Inertial SLAM & RGB-D Depth).\n"
    updates.append((yolo_summary_elem[0], yolo_summary_elem[1], yolo_summary_text))

# 4. Update Element 204 (3.1 - Kesimpulan)
kesimpulan_elem = None
for elem in body:
    if "paragraph" not in elem: continue
    t = "".join(r.get("textRun",{}).get("content","") for r in elem["paragraph"].get("elements",[]))
    if "Pada fase Foresight, drone yang dilengkapi thermal camera, sensor IoT, dan GPS Mapping" in t:
        kesimpulan_elem = (elem.get("startIndex"), elem.get("endIndex"))
        break

if kesimpulan_elem:
    kesimpulan_text = "Pada fase Foresight, drone VIGIL yang dilengkapi fusi kamera termal-RGB (Dual-Stream YOLOv8), sensor RGB-D/LiDAR, dan jaringan IoT tanah berbasis TEG melakukan pemantauan otonom untuk mendeteksi anomali suhu dan asap sejak dini. Pada fase Forestigation, diterapkan strategi pemadaman dua tahap: drone BLAZE melakukan pemadaman surface fire menggunakan mekanisme pelepasan (release/drop-off mechanism) bola pemadam MAP dan penyemprotan wetting agent, sementara pemadaman subsurface gambut dalam diselesaikan oleh Tim Satgas Karhutla darat via water injection berbasis presisi koordinat GCS. Pada fase Forestoration, VIGIL melakukan pemindaian multispektral tanah (Random Forest Regression) dan rekomendasi vegetasi (RF Classifier + AHP-TOPSIS), disusul pelepasan kapsul seed ball biodegradable oleh BLAZE untuk pemulihan ekosistem.\n"
    updates.append((kesimpulan_elem[0], kesimpulan_elem[1], kesimpulan_text))

# Sort updates descending by start index to prevent shifting
updates.sort(key=lambda x: x[0], reverse=True)

reqs = []
for si, ei, new_t in updates:
    print(f"Updating element at range ({si}, {ei})...")
    reqs.append({'deleteContentRange': {'range': {'startIndex': si, 'endIndex': ei}}})
    reqs.append({'insertText': {'location': {'index': si}, 'text': new_t}})

if reqs:
    svc.documents().batchUpdate(documentId=DOC_ID, body={'requests': reqs}).execute()
    print("Full document top-to-bottom alignment completed successfully!")

