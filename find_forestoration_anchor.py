"""
Script untuk mencari paragraf yang mengandung teks 'Sebelum penyebaran benih'
"""
import sys
from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_CREDS_FILE = r"D:\KIM26\API\docs.json"
DOCUMENT_ID = "1G6L8V_cZPrXzkgbXRlEa8k51Z2CG-CoK99aYKOpbBTM"
SCOPES = ["https://www.googleapis.com/auth/documents"]

def get_service():
    creds = service_account.Credentials.from_service_account_file(DOCS_CREDS_FILE, scopes=SCOPES)
    return build("docs", "v1", credentials=creds)

def main():
    service = get_service()
    doc = service.documents().get(documentId=DOCUMENT_ID).execute()
    body_content = doc.get("body", {}).get("content", [])

    for element in body_content:
        if "paragraph" not in element:
            continue
        para = element["paragraph"]
        full_text = ""
        for elem in para.get("elements", []):
            if "textRun" in elem:
                full_text += elem["textRun"].get("content", "")
        
        full_text = full_text.strip()
        if "Sebelum penyebaran benih" in full_text or "Forestoration" in full_text or "Setelah area dinyatakan aman" in full_text:
            print(f"[{element['startIndex']:6d}] {repr(full_text[:200])}")

if __name__ == "__main__":
    main()
