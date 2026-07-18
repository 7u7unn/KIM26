"""
Script untuk menyisipkan sub-judul 2.2.4 Fase Forestoration
ke dalam dokumen Google Docs.
"""

import sys
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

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

    # Cari teks anchor
    anchor_text = "Setelah kebakaran berhasil dipadamkan, drone kemudian memasuki tahap akhir, yaitu Forestoration"
    found_idx = None

    for element in body_content:
        if "paragraph" not in element:
            continue
        para = element["paragraph"]
        
        full_text = ""
        for elem in para.get("elements", []):
            if "textRun" in elem:
                full_text += elem["textRun"].get("content", "")
        
        if anchor_text in full_text:
            # Karena anchor text ada di tengah paragraf, kita harus menghitung index pastinya
            offset = full_text.find(anchor_text)
            found_idx = element["startIndex"] + offset
            break

    if found_idx is None:
        print("Teks anchor untuk Fase Forestoration tidak ditemukan.")
        sys.exit(1)

    print(f"Ditemukan index untuk Forestoration: {found_idx}")

    # Buat requests untuk memisahkan paragraf dan membuat heading
    heading_text = "2.2.4 Fase Forestoration: Pemulihan Ekosistem Pasca-Kebakaran"
    text_to_insert = "\n\n" + heading_text + "\n"
    
    requests = [
        # 1. Sisipkan teks heading
        {
            "insertText": {
                "location": {"index": found_idx},
                "text": text_to_insert
            }
        },
        # 2. Terapkan HEADING_3
        {
            "updateParagraphStyle": {
                "range": {
                    "startIndex": found_idx + 2, # +2 karena \n\n
                    "endIndex": found_idx + 2 + len(heading_text)
                },
                "paragraphStyle": {
                    "namedStyleType": "HEADING_3"
                },
                "fields": "namedStyleType"
            }
        },
        # 3. Bold text
        {
            "updateTextStyle": {
                "range": {
                    "startIndex": found_idx + 2,
                    "endIndex": found_idx + 2 + len(heading_text)
                },
                "textStyle": {
                    "bold": True,
                    "italic": False
                },
                "fields": "bold,italic"
            }
        }
    ]

    try:
        service.documents().batchUpdate(
            documentId=DOCUMENT_ID,
            body={"requests": requests}
        ).execute()
        print("BERHASIL! Sub-judul 2.2.4 Fase Forestoration telah ditambahkan.")
    except HttpError as e:
        print(f"ERROR: {e}")

if __name__ == "__main__":
    main()
