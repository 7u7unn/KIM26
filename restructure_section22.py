"""
Script untuk merestrukturisasi Bagian 2.2 Tawaran Solusi
dengan menambahkan sub-judul (sub-heading) per fase:
  2.2.1 Arsitektur Sistem
  2.2.2 Fase Foresight
  2.2.3 Fase Forestigation
  2.2.4 Fase Forestoration
  2.2.5 Platform Data & Dashboard Monitoring
"""

import sys
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# === KONFIGURASI ===
DOCS_CREDS_FILE = r"D:\KIM26\API\docs.json"
DOCUMENT_ID = "1G6L8V_cZPrXzkgbXRlEa8k51Z2CG-CoK99aYKOpbBTM"
SCOPES = ["https://www.googleapis.com/auth/documents"]

def get_service():
    creds = service_account.Credentials.from_service_account_file(
        DOCS_CREDS_FILE, scopes=SCOPES
    )
    return build("docs", "v1", credentials=creds)

def get_document(service):
    return service.documents().get(documentId=DOCUMENT_ID).execute()

def extract_body_content(doc):
    """Mengambil semua elemen dari body dokumen."""
    return doc.get("body", {}).get("content", [])

def find_paragraph_start_index(body_content, search_text):
    """
    Mencari startIndex dari paragraf yang mengandung search_text.
    Menggabungkan semua textRun dalam satu paragraf sebelum mencari.
    """
    for element in body_content:
        if "paragraph" not in element:
            continue
        para = element["paragraph"]
        full_text = ""
        for elem in para.get("elements", []):
            if "textRun" in elem:
                full_text += elem["textRun"].get("content", "")
        if search_text in full_text:
            return element["startIndex"]
    return None

def make_heading_requests(index, heading_text):
    """
    Membuat requests untuk menyisipkan heading sebelum paragraf di index tertentu.
    Urutan:
      1. insertText - menyisipkan teks judul + newline
      2. updateParagraphStyle - menerapkan style HEADING_3
      3. updateTextStyle - menerapkan Bold
    """
    text_to_insert = heading_text + "\n"
    text_len = len(text_to_insert)
    
    return [
        # 1. Sisipkan teks heading
        {
            "insertText": {
                "location": {"index": index},
                "text": text_to_insert
            }
        },
        # 2. Apply HEADING_3 paragraph style
        {
            "updateParagraphStyle": {
                "range": {
                    "startIndex": index,
                    "endIndex": index + text_len
                },
                "paragraphStyle": {
                    "namedStyleType": "HEADING_3"
                },
                "fields": "namedStyleType"
            }
        },
        # 3. Pastikan teks bold dan tidak italic
        {
            "updateTextStyle": {
                "range": {
                    "startIndex": index,
                    "endIndex": index + text_len - 1  # exclude newline
                },
                "textStyle": {
                    "bold": True,
                    "italic": False
                },
                "fields": "bold,italic"
            }
        }
    ]

def main():
    print("=" * 60)
    print("FORESTCUE - Restrukturisasi Subbab 2.2 Tawaran Solusi")
    print("=" * 60)

    # 1. Auth & akses dokumen
    print("\nAutentikasi service account...")
    service = get_service()
    doc = get_document(service)
    print(f"Dokumen: '{doc.get('title')}'")

    body_content = extract_body_content(doc)
    print(f"Total elemen dalam body: {len(body_content)}")

    # 2. Definisikan sub-judul dan anchor text pencarian
    #    Urutan: dari BAWAH ke ATAS agar index tidak bergeser saat insert
    subheadings = [
        {
            "heading": "2.2.5 Platform Data dan Dashboard Monitoring",
            "anchor": "Forestcue memanfaatkan jaringan IoT untuk menghubungkan"
        },
        {
            "heading": "2.2.4 Fase Forestoration: Pemulihan Ekosistem Pasca-Kebakaran",
            "anchor": "Setelah area dinyatakan aman oleh UAV pemantau"
        },
        {
            "heading": "2.2.3 Fase Forestigation: Penanggulangan Kebakaran",
            "anchor": "Ketika alarm peringatan dini terpicu"
        },
        {
            "heading": "2.2.2 Fase Foresight: Pemantauan dan Deteksi Dini",
            "anchor": "Pada tahap Foresight, drone berfungsi pada fase pemantauan"
        },
        {
            "heading": "2.2.1 Arsitektur Sistem: UAV Swarm dan Ground Sensor Network",
            "anchor": "Ekosistem Forestcue dirancang sebagai sistem terintegrasi"
        },
    ]

    # 3. Cari indeks setiap paragraf & simpan
    print("\nMencari posisi paragraf target...")
    found = []
    for item in subheadings:
        idx = find_paragraph_start_index(body_content, item["anchor"])
        if idx is not None:
            found.append({
                "heading": item["heading"],
                "index": idx,
                "anchor": item["anchor"][:50] + "..."
            })
            print(f"  DITEMUKAN: index={idx} | '{item['anchor'][:50]}...'")
        else:
            print(f"  TIDAK DITEMUKAN: '{item['anchor'][:50]}...'")
            print(f"  --> Lewati: '{item['heading']}'")

    if not found:
        print("\nTidak ada paragraf yang ditemukan. Keluar.")
        sys.exit(1)

    # 4. Urutkan dari index TERBESAR ke TERKECIL (bottom-up)
    #    agar penyisipan tidak menggeser index paragraf di atas
    found.sort(key=lambda x: x["index"], reverse=True)

    # 5. Bangun semua requests
    print(f"\nMembuat {len(found)} set heading requests (bottom-up)...")
    all_requests = []
    for item in found:
        requests = make_heading_requests(item["index"], item["heading"])
        all_requests.extend(requests)
        print(f"  + '{item['heading']}' di index {item['index']}")

    # 6. Jalankan batchUpdate
    print(f"\nMenjalankan batchUpdate ({len(all_requests)} operasi)...")
    try:
        result = service.documents().batchUpdate(
            documentId=DOCUMENT_ID,
            body={"requests": all_requests}
        ).execute()
        print("BERHASIL! Semua sub-judul berhasil disisipkan.")
    except HttpError as e:
        print(f"ERROR: {e}")
        # Tampilkan detail error untuk debugging
        import json
        try:
            err_content = json.loads(e.content.decode())
            print(json.dumps(err_content, indent=2))
        except Exception:
            pass
        sys.exit(1)

    print("\n" + "=" * 60)
    print("Selesai! Lihat hasilnya di:")
    print(f"https://docs.google.com/document/d/{DOCUMENT_ID}/edit")

if __name__ == "__main__":
    main()
