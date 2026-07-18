"""
Script untuk merapikan subbab 2.2.1, 2.2.2, dan 2.2.4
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

    requests = []
    
    # 1. Hapus heading 2.2.2 yang salah tempat (bertumpuk dengan 2.2.1)
    # Kita cari elemen heading yang teksnya persis "2.2.2 Fase Foresight: Pemantauan dan Deteksi Dini\n"
    # atau kita cari saja lewat teks
    found_222_wrong = None
    for element in body_content:
        if "paragraph" not in element:
            continue
        full_text = ""
        for elem in element["paragraph"].get("elements", []):
            if "textRun" in elem:
                full_text += elem["textRun"].get("content", "")
        
        if "2.2.2 Fase Foresight: Pemantauan dan Deteksi Dini" in full_text and "2.2.1" not in full_text:
            # Pastikan ini heading yang salah tempat (biasanya index berdekatan dengan 2.2.1)
            found_222_wrong = element
            break

    if found_222_wrong:
        start_idx = found_222_wrong["startIndex"]
        end_idx = found_222_wrong["endIndex"]
        requests.append({
            "deleteContentRange": {
                "range": {
                    "startIndex": start_idx,
                    "endIndex": end_idx
                }
            }
        })
        print(f"[-] Menghapus heading 2.2.2 yang bertumpuk di index {start_idx}")

    # 2. Cari lokasi yang BENAR untuk 2.2.2 (Sebelum kata "Pada tahap Foresight")
    # Karena kita akan menghapus teks sebelumnya, index akan bergeser.
    # Kita gunakan replaceAllText saja untuk menyisipkan heading dengan aman tanpa peduli pergeseran index.
    
    # Hati-hati, replaceAllText tidak bisa styling heading, tapi kita bisa pakai trick ini 
    # hanya jika kita menghitung ulang offset. Lebih aman ambil dokumen lagi setelah delete.
    
    if requests:
        service.documents().batchUpdate(documentId=DOCUMENT_ID, body={"requests": requests}).execute()
        requests = []
        doc = service.documents().get(documentId=DOCUMENT_ID).execute()
        body_content = doc.get("body", {}).get("content", [])

    # Fungsi pembantu untuk mencari teks dan offsetnya
    def find_text_offset(text_to_find):
        for element in body_content:
            if "paragraph" not in element:
                continue
            full_text = ""
            for elem in element["paragraph"].get("elements", []):
                if "textRun" in elem:
                    full_text += elem["textRun"].get("content", "")
            if text_to_find in full_text:
                return element["startIndex"] + full_text.find(text_to_find)
        return None

    # Sisipkan 2.2.2 yang benar
    anchor_222 = "Pada tahap Foresight, drone berfungsi pada fase pemantauan"
    idx_222 = find_text_offset(anchor_222)
    
    # Sisipkan 2.2.4
    anchor_224 = "Setelah kebakaran berhasil dipadamkan, drone kemudian memasuki tahap akhir, yaitu Forestoration"
    idx_224 = find_text_offset(anchor_224)

    # Karena kita akan insert dari index terbesar ke terkecil agar tidak bergeser
    insertions = []
    if idx_222:
        insertions.append({
            "idx": idx_222,
            "text": "2.2.2 Fase Foresight: Pemantauan dan Deteksi Dini"
        })
    if idx_224:
        insertions.append({
            "idx": idx_224,
            "text": "2.2.4 Fase Forestoration: Pemulihan Ekosistem Pasca-Kebakaran"
        })

    insertions.sort(key=lambda x: x["idx"], reverse=True)

    for ins in insertions:
        idx = ins["idx"]
        htext = ins["text"]
        text_to_insert = "\n\n" + htext + "\n"
        
        requests.extend([
            {
                "insertText": {
                    "location": {"index": idx},
                    "text": text_to_insert
                }
            },
            {
                "updateParagraphStyle": {
                    "range": {
                        "startIndex": idx + 2,
                        "endIndex": idx + 2 + len(htext)
                    },
                    "paragraphStyle": {"namedStyleType": "HEADING_3"},
                    "fields": "namedStyleType"
                }
            },
            {
                "updateTextStyle": {
                    "range": {
                        "startIndex": idx + 2,
                        "endIndex": idx + 2 + len(htext)
                    },
                    "textStyle": {"bold": True, "italic": False},
                    "fields": "bold,italic"
                }
            }
        ])

    if requests:
        service.documents().batchUpdate(documentId=DOCUMENT_ID, body={"requests": requests}).execute()
        print("[+] Berhasil memisahkan dan merapikan subbab 2.2.2 dan 2.2.4!")
    else:
        print("[!] Tidak ada yang perlu diubah.")

if __name__ == "__main__":
    main()
