#!/usr/bin/env python3
"""
Diagnose: List ALL files accessible by each service account.
"""

import json
from google.oauth2 import service_account
from googleapiclient.discovery import build

DRIVE_SA = "/home/jundial/KIM26/API/drive.json"
DOCS_SA  = "/home/jundial/KIM26/API/docs.json"

def list_all_files(sa_path, label):
    creds = service_account.Credentials.from_service_account_file(
        sa_path,
        scopes=["https://www.googleapis.com/auth/drive.readonly"]
    )
    svc = build("drive", "v3", credentials=creds)

    print(f"\n=== Files accessible by [{label}] ({sa_path.split('/')[-1]}) ===")
    try:
        results = svc.files().list(
            q="trashed=false",
            fields="files(id, name, mimeType, modifiedTime)",
            pageSize=50
        ).execute()
        files = results.get("files", [])
        if not files:
            print("  [NONE] Tidak ada file yang dapat diakses.")
            print("  -> Pastikan dokumen sudah di-share ke email service account ini.")
        for f in files:
            mime = f.get("mimeType","")
            short_mime = mime.replace("application/vnd.google-apps.","")
            print(f"  [{short_mime:12}] {f['name'][:80]}")
            print(f"               ID: {f['id']}")
    except Exception as e:
        print(f"  [ERROR] {e}")

    # Juga coba cari dengan nama mengandung kata kunci
    print(f"\n--- Search 'KRPA' in [{label}] ---")
    try:
        results = svc.files().list(
            q="name contains 'KRPA' and trashed=false",
            fields="files(id, name, mimeType)",
            pageSize=20
        ).execute()
        for f in results.get("files", []):
            print(f"  FOUND: {f['name']} (ID: {f['id']})")
        if not results.get("files"):
            print("  Not found with 'KRPA' keyword either.")
    except Exception as e:
        print(f"  [ERROR] {e}")

    print(f"\n--- Search 'Salinan' in [{label}] ---")
    try:
        results = svc.files().list(
            q="name contains 'Salinan' and trashed=false",
            fields="files(id, name, mimeType)",
            pageSize=20
        ).execute()
        for f in results.get("files", []):
            print(f"  FOUND: {f['name']} (ID: {f['id']})")
        if not results.get("files"):
            print("  Not found with 'Salinan' keyword either.")
    except Exception as e:
        print(f"  [ERROR] {e}")

list_all_files(DRIVE_SA, "drive.json SA")
list_all_files(DOCS_SA,  "docs.json SA")

print("\n=== Service Account Emails ===")
for f, label in [(DRIVE_SA,"drive"), (DOCS_SA,"docs")]:
    with open(f) as fh:
        data = json.load(fh)
    print(f"  [{label}] {data['client_email']}")
print("\nPastikan KEDUA email di atas sudah diberi akses Editor ke dokumen Google Docs-nya.")
