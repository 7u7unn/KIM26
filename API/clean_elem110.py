#!/usr/bin/env python3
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
    if "Pada Tahap Pertama (Surface Suppression), drone BLAZE menjatuhkan fire-extinguishing ball" in t:
        target_elem = (elem.get("startIndex"), elem.get("endIndex"), t)
        break

clean_text = "Pada Tahap Pertama (Surface Suppression), drone BLAZE menjatuhkan fire-extinguishing ball berbahan dasar Mono-Ammonium Phosphate (MAP) menggunakan mekanisme pelepasan otonom (release/drop-off mechanism) dari udara untuk memadamkan api vegetasi permukaan pada fase awal (spot fire) sebelum berkembang menjadi kebakaran besar. Studi eksperimental membuktikan bahwa bola pemadam MAP seberat 0,5 kg efektif memadamkan api awal pada vegetasi pendek dengan cakupan radius sekitar 1 meter per bola melalui mekanisme pelepasan khusus (Aydin et al., 2019). Pemilihan MAP sebagai agen pemadam didasarkan pada profil keamanan kimianya, berbeda dengan aerial retardants industri konvensional yang dilaporkan mengandung logam berat beracun seperti vanadium, kromium, kadmium, dan timbal hingga 4–2.880 kali di atas batas aman air minum EPA (Schammel et al., 2024).\n"

if target_elem:
    si, ei, _ = target_elem
    reqs = [
        {'deleteContentRange': {'range': {'startIndex': si, 'endIndex': ei}}},
        {'insertText': {'location': {'index': si}, 'text': clean_text}}
    ]
    svc.documents().batchUpdate(documentId=DOC_ID, body={'requests': reqs}).execute()
    print("Element 110 cleaned up successfully!")

