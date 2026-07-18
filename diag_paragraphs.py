"""
Script diagnosis: cetak semua paragraf di sekitar section 2.2 Forestoration
untuk menemukan anchor text yang tepat.
"""

import sys
from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_CREDS_FILE = r"D:\KIM26\API\docs.json"
DOCUMENT_ID = "1G6L8V_cZPrXzkgbXRlEa8k51Z2CG-CoK99aYKOpbBTM"
SCOPES = ["https://www.googleapis.com/auth/documents"]

def get_service():
    creds = service_account.Credentials.from_service_account_file(
        DOCS_CREDS_FILE, scopes=SCOPES
    )
    return build("docs", "v1", credentials=creds)

def main():
    service = get_service()
    doc = service.documents().get(documentId=DOCUMENT_ID).execute()
    body_content = doc.get("body", {}).get("content", [])

    print("=== SEMUA PARAGRAF (index, 120 karakter pertama) ===\n")
    for element in body_content:
        if "paragraph" not in element:
            continue
        para = element["paragraph"]
        full_text = ""
        for elem in para.get("elements", []):
            if "textRun" in elem:
                full_text += elem["textRun"].get("content", "")
        full_text = full_text.strip()
        if full_text:
            start = element["startIndex"]
            print(f"[{start:6d}] {repr(full_text[:120])}")

if __name__ == "__main__":
    main()
