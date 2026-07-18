"""
Diagnostic: cetak paragraf di range index 10000-22000 (section 2.2)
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

    output_path = r"D:\KIM26\diag_section22.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        for element in body_content:
            if "paragraph" not in element:
                continue
            para = element["paragraph"]
            start = element["startIndex"]
            if start < 9000 or start > 22000:
                continue
            full_text = ""
            for elem in para.get("elements", []):
                if "textRun" in elem:
                    full_text += elem["textRun"].get("content", "")
            full_text = full_text.strip()
            if full_text:
                style = para.get("paragraphStyle", {}).get("namedStyleType", "NORMAL")
                line = f"[{start:6d}][{style}] {repr(full_text[:150])}\n"
                f.write(line)
    print(f"Saved to {output_path}")

if __name__ == "__main__":
    main()
