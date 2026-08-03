#!/usr/bin/env python3
"""
PERSINGKAT BAB 2 — Maksimal 1 paragraf per subbab.
+ Renumber semua label gambar yang tersisa di BAB 2.

Gambar yang ADA di BAB 2 saat ini:
  elem 50  → Gambar 2.1 (WRI siklus kebakaran)      → tetap 2.1
  elem 54  → Gambar 2.2 (WRI peta global)            → tetap 2.2
  elem 57  → Gambar 2.3 (SiPongi grafik)             → tetap 2.3
  elem 67  → Gambar 2.4 (Arsitektur sistem)          → tetap 2.4
  elem 78  → Gambar 2.7 (Pemadaman BLAZE - ball)     → ganti ke 2.5
  elem 81  → Gambar 2.8 (Pemadaman BLAZE - spray)    → ganti ke 2.6
  elem 91  → Gambar 2.13 (Pipeline AI)               → ganti ke 2.7
  elem 101 → Gambar 2.14 (Timeline)                  → ganti ke 2.8

Gambar 2.5, 2.6, 2.9-2.12 sudah TIDAK ada di dokumen.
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

all_paras = []
for i, elem in enumerate(body):
    if "paragraph" in elem:
        para = elem["paragraph"]
        style = para.get("paragraphStyle", {}).get("namedStyleType", "?")
        full_text = "".join(
            e.get("textRun", {}).get("content", "")
            for e in para.get("elements", [])
            if "textRun" in e
        )
        has_image = any("inlineObjectElement" in e for e in para.get("elements", []))
        si = elem.get("startIndex")
        ei = elem.get("endIndex")
        all_paras.append({"idx": i, "si": si, "ei": ei, "style": style,
                          "text": full_text.strip(), "has_image": has_image})

def find_para(keyword, style_filter=None):
    for p in all_paras:
        if keyword in p["text"]:
            if style_filter is None or p["style"] == style_filter:
                return p
    return None

# ============================================================
# TEKS BARU — 1 paragraf per subbab, minim kurung, clean
# ============================================================

# 2.1 Pemicu Gagasan
TEXT_21 = (
    "Kebakaran hutan dan lahan merupakan bencana yang berulang setiap musim kemarau di Indonesia dan "
    "menimbulkan kerugian ekologis, ekonomi, serta kesehatan yang masif (Cahyono dkk., 2015; Pinem dkk., 2022). "
    "Kebakaran gambut secara khusus melepaskan emisi karbon dalam skala besar yang memperparah krisis iklim "
    "global, sementara secara lokal asap yang dihasilkan menyebabkan ratusan ribu kasus ISPA dan kerugian "
    "ekonomi yang diperkirakan mencapai 16 miliar USD pada 2015 saja (Harrison dkk., 2009; Pasai, 2020). "
    "Berbagai upaya mitigasi yang ada masih bersifat parsial dan tidak terintegrasi dari pencegahan hingga "
    "pemulihan ekosistem, sehingga diperlukan sistem terpadu berbasis AI dan IoT yang mampu beroperasi "
    "secara responsif dan berkelanjutan dari hulu ke hilir (Syaufina, 2021; Firmansyah dkk., 2024)."
)

# 2.2 Tawaran Solusi
TEXT_22 = (
    "Forestcue dikembangkan sebagai respons atas keterbatasan sistem mitigasi yang ada, mengintegrasikan "
    "AI, IoT, GIS, dan teknologi drone dalam satu ekosistem terpadu yang beroperasi melalui tiga fase utama: "
    "Foresight untuk pencegahan dan deteksi dini, Forestigation untuk penanggulangan kebakaran, dan "
    "Forestoration untuk pemulihan ekosistem pasca-kebakaran."
)

# 2.2.1 Arsitektur Sistem
TEXT_221 = (
    "Ekosistem Forestcue dibangun dari dua drone kustom terspesialisasi yang bekerja sinergis: VIGIL sebagai "
    "satuan udara pemantau yang dilengkapi kamera thermal radiometrik, kamera RGB, sensor LiDAR, dan unit "
    "edge computing untuk patroli dan deteksi anomali secara otonom; serta BLAZE sebagai eksekutor respons "
    "lapangan berupa hexacopter kelas berat dengan modul mounting yang dapat diganti antara Modul Pemadaman "
    "dan Modul Seeder sesuai kebutuhan misi. Keduanya dikendalikan oleh Ground Control System yang juga "
    "mengintegrasikan jaringan sensor tanah nirkabel untuk deteksi dini kebakaran gambut bawah permukaan "
    "sebagaimana ditampilkan pada Gambar 2.4 (Liu dkk., 2022; Zhao dkk., 2021)."
)

# 2.2.2 Fase Foresight
TEXT_222 = (
    "Pada fase Foresight, VIGIL berpatroli secara otonom untuk mendeteksi anomali suhu dan titik api "
    "menggunakan fusi kamera thermal-RGB yang diproses oleh model YOLOv8 dengan latensi di bawah 50 ms, "
    "sementara GCS secara paralel menghasilkan peta risiko kebakaran harian berbasis data FIRMS, BMKG, BRGM, "
    "dan Sentinel-2 menggunakan ensemble XGBoost dan Random Forest (Shmuel & Heifetz, 2022; Ramadan dkk., 2024). "
    "Setiap anomali yang terdeteksi baik dari VIGIL maupun sensor CO/CO₂ tanah langsung memicu peringatan dini "
    "kepada Satgas Karhutla dan mengaktifkan prediksi penyebaran api berbasis model Cellular Automata dan "
    "ConvLSTM untuk memandu respons BLAZE secara proaktif (Andrianarivony & Akhloufi, 2024)."
)

# 2.2.3 Fase Forestigation
TEXT_223 = (
    "Fase Forestigation menerapkan strategi pemadaman dua tahap: BLAZE memadamkan api permukaan dengan "
    "melepaskan bola pemadam berbahan Mono-Ammonium Phosphate yang aman secara kimiawi dan lebih baik "
    "dari retardants konvensional yang mengandung logam berat (Aydin dkk., 2019; Schammel dkk., 2024), "
    "dilengkapi penyemprotan water-based wetting agent untuk menekan penyebaran api ke lapisan gambut; "
    "kemudian GCS meneruskan koordinat presisi lokasi smoldering kepada Satgas Karhutla untuk melakukan "
    "water injection langsung ke lapisan gambut, metode yang terbukti 50% lebih cepat dan lebih hemat air "
    "dibanding penyemprotan konvensional (Mulyasih dkk., 2022). Operasi kedua drone ini diilustrasikan "
    "pada Gambar 2.5 dan 2.6."
)

# 2.2.4 Fase Forestoration
TEXT_224 = (
    "Setelah api padam, BLAZE beralih ke Modul Seeder untuk fase Forestoration, diawali VIGIL yang melakukan "
    "pemindaian multispektral guna memetakan kondisi tanah dan merekomendasikan spesies benih yang sesuai "
    "secara ekologis melalui kombinasi Random Forest dan metode AHP-TOPSIS (Enriquez dkk., 2025; Rajan dkk., 2026). "
    "BLAZE kemudian menyebarkan seed ball biodegradable yang mampu meningkatkan tingkat perkecambahan hingga "
    "30–60% pada spesies pioneer tropis, dengan VIGIL melakukan monitoring NDVI berkala untuk mengevaluasi "
    "keberhasilan revegetasi secara berkelanjutan (Shteto dkk., 2025; Triasto, 2019)."
)

# 2.2.5 Platform Data dan Dashboard
TEXT_225 = (
    "Seluruh komponen Forestcue terhubung melalui arsitektur data berlapis menuju GCS secara real-time: "
    "node sensor IoT di lapangan menggunakan LoRaWAN dengan topologi Chain Relay untuk transmisi data CO/CO₂ "
    "dan kondisi gambut, didukung sistem pemanen energi hybrid yang menggabungkan thermoelectric generator "
    "dan sel surya sub-kanopi sehingga beroperasi tanpa penggantian baterai hingga 10–15 tahun "
    "(Braz dkk., 2021; Michalczuk dkk., 2022; Delgado dkk., 2020). GCS memfusikan data dari tujuh sumber "
    "untuk menjalankan empat subsistem AI secara terpadu — peta risiko harian, prediksi penyebaran api, "
    "deteksi titik api real-time, dan rekomendasi benih per plot — yang divisualisasikan melalui dashboard "
    "yang juga terintegrasi dengan SiPongi+ dan data BRGM SIPALAGA sebagaimana ditunjukkan pada Gambar 2.7."
)

# 2.3 Pihak yang Terlibat
TEXT_23 = (
    "Implementasi Forestcue melibatkan kolaborasi lintas sektor: pemerintah melalui KLHK, BNPB, BMKG, BRGM, "
    "Kemenhub, dan BRIN; Satgas Karhutla sebagai pelaksana operasional lapangan; akademisi dan teknisi di "
    "bidang AI, IoT, robotika, dan kehutanan; investor dan perusahaan teknologi sebagai pendukung finansial "
    "dan infrastruktur; serta masyarakat lokal yang diberdayakan sebagai operator drone dan tim pemulihan "
    "ekosistem berkat pengetahuan mendalam mereka terhadap kondisi lingkungan setempat."
)

# 2.4 Langkah Strategis
TEXT_24 = (
    "Implementasi Forestcue dilaksanakan dalam lima tahap: riset dan perancangan sistem berbasis data KLHK, "
    "BNPB, dan BMKG selama 6–12 bulan; pengembangan dan uji coba prototipe drone serta sistem AI di "
    "laboratorium dan lapangan selama 12–18 bulan; implementasi awal pada wilayah gambut percontohan dengan "
    "instalasi jaringan sensor dan koordinasi izin BVLOS; evaluasi efektivitas melalui perbandingan sebelum-"
    "sesudah terhadap data historis SiPongi dengan KPI terukur mencakup waktu deteksi, luas area terbakar, "
    "dan survival rate revegetasi; serta ekspansi ke wilayah rawan lain disertai pelatihan masyarakat dan "
    "kolaborasi riset jangka panjang sebagaimana dirinci pada Gambar 2.8."
)

# ============================================================
# IDENTIFIKASI PARAGRAF YANG AKAN DIDELETE
# Mapping elem index:
# 2.1: heading elem 43, normal text: 44, 45 → hapus keduanya
# 2.2: heading elem 59, normal text: 60 → hapus
# 2.2.1: heading elem 62, normal text: 63, 64 → hapus keduanya
# 2.2.2: heading elem 69, normal text: 70, 71 → hapus keduanya
# 2.2.3: heading elem 72, normal text: 73, 74 → hapus keduanya
# 2.2.4: heading elem 83, normal text: 84, 85 → hapus keduanya
# 2.2.5: heading elem 86, normal text: 87, 88 → hapus keduanya
# 2.3:   heading elem 93, normal text: 94, 95 → hapus keduanya
# 2.4:   heading elem 96, normal text: 97, 98 → hapus keduanya
# ============================================================

target_idx_to_delete = {44, 45, 60, 63, 64, 70, 71, 73, 74, 84, 85, 87, 88, 94, 95, 97, 98}

delete_ranges = []
for p in all_paras:
    if p["idx"] in target_idx_to_delete and p["style"] == "NORMAL_TEXT" and not p["has_image"] and p["text"]:
        delete_ranges.append((p["si"], p["ei"] - 1, f"elem{p['idx']}"))

delete_ranges.sort(key=lambda x: x[0], reverse=True)
print(f"[INFO] Delete operations planned: {len(delete_ranges)}")
for dr in delete_ranges:
    print(f"  [{dr[2]}] si={dr[0]}, ei={dr[1]}")

# ============================================================
# BATCH 1: DELETE old paragraphs
# ============================================================
requests_del = []
for si, ei, label in delete_ranges:
    if si < ei:
        requests_del.append({
            "deleteContentRange": {"range": {"startIndex": si, "endIndex": ei}}
        })

print(f"\n[BATCH 1] Deleting {len(requests_del)} old paragraphs...")
svc.documents().batchUpdate(documentId=DOC_ID, body={"requests": requests_del}).execute()
print("[BATCH 1] Done.")

# ============================================================
# Re-read document
# ============================================================
print("\n[INFO] Re-reading document...")
doc2 = svc.documents().get(documentId=DOC_ID).execute()
body2 = doc2.get("body", {}).get("content", [])

all_paras2 = []
for i, elem in enumerate(body2):
    if "paragraph" in elem:
        para = elem["paragraph"]
        style = para.get("paragraphStyle", {}).get("namedStyleType", "?")
        full_text = "".join(
            e.get("textRun", {}).get("content", "")
            for e in para.get("elements", [])
            if "textRun" in e
        )
        has_image = any("inlineObjectElement" in e for e in para.get("elements", []))
        si = elem.get("startIndex")
        ei = elem.get("endIndex")
        all_paras2.append({"idx": i, "si": si, "ei": ei, "style": style,
                           "text": full_text.strip(), "has_image": has_image})

def find2(keyword, style_filter=None):
    for p in all_paras2:
        if keyword in p["text"]:
            if style_filter is None or p["style"] == style_filter:
                return p
    return None

# ============================================================
# BATCH 2: INSERT new paragraphs (from largest to smallest)
# ============================================================
def make_insert(index, text):
    return {"insertText": {"location": {"index": index}, "text": text + "\n"}}

requests_ins = []

# Locate heading positions (ei = insert point after heading newline)
h24 = find2("2.4 Langkah Strategis", "HEADING_2")
h23 = find2("2.3 Pihak yang Terlibat", "HEADING_2")
h225 = find2("2.2.5 Platform Data", "HEADING_3")
h224 = find2("2.2.4 Fase Forestoration", "HEADING_3")
h223 = find2("2.2.3 Fase Forestigation", "HEADING_3")
h222 = find2("2.2.2 Fase Foresight", "HEADING_3")
h221 = find2("2.2.1 Arsitektur Sistem", "HEADING_3")
h22  = find2("2.2 Tawaran Solusi", "HEADING_2")
h21  = find2("2.1 Pemicu Gagasan", "HEADING_2")

for label, heading, text in [
    ("2.4", h24, TEXT_24),
    ("2.3", h23, TEXT_23),
    ("2.2.5", h225, TEXT_225),
    ("2.2.4", h224, TEXT_224),
    ("2.2.3", h223, TEXT_223),
    ("2.2.2", h222, TEXT_222),
    ("2.2.1", h221, TEXT_221),
    ("2.2",   h22,  TEXT_22),
    ("2.1",   h21,  TEXT_21),
]:
    if heading:
        idx = heading["ei"]
        requests_ins.append(make_insert(idx, text))
        print(f"[INSERT] {label} at si={idx}")
    else:
        print(f"[WARN] Heading for {label} not found!")

print(f"\n[BATCH 2] Inserting {len(requests_ins)} new paragraphs...")
svc.documents().batchUpdate(documentId=DOC_ID, body={"requests": requests_ins}).execute()
print("[BATCH 2] Done.")

# ============================================================
# BATCH 3: RENUMBER figure labels
# Gambar yang tersisa dan urutan barunya:
# "Gambar 2.1 Siklus..." → tetap 2.1
# "Gambar 2.2 Peta..."   → tetap 2.2
# "Gambar 2.3 Grafik..." → tetap 2.3
# "Gambar 2.4 Arsitektur sistem..." → tetap 2.4
# "Gambar 2.7 Operasi Pemadaman BLAZE: Pelepasan..." → ganti ke 2.5
# "Gambar 2.8 Operasi Pemadaman BLAZE: Penyemprotan..." → ganti ke 2.6
# "Gambar 2.13 Arsitektur Pipeline AI..." → ganti ke 2.7
# "Gambar 2.14 Timeline..." → ganti ke 2.8
# ============================================================
print("\n[INFO] Re-reading document for figure renumbering...")
doc3 = svc.documents().get(documentId=DOC_ID).execute()
body3 = doc3.get("body", {}).get("content", [])

all_paras3 = []
for i, elem in enumerate(body3):
    if "paragraph" in elem:
        para = elem["paragraph"]
        style = para.get("paragraphStyle", {}).get("namedStyleType", "?")
        # Collect full text with element details for replacement
        elements = para.get("elements", [])
        full_text = "".join(
            e.get("textRun", {}).get("content", "")
            for e in elements if "textRun" in e
        )
        si = elem.get("startIndex")
        ei = elem.get("endIndex")
        all_paras3.append({"idx": i, "si": si, "ei": ei, "style": style,
                           "text": full_text.strip(), "elements": elements})

# Build replace requests for figure labels
figure_renames = [
    # (old_label_fragment, new_full_label)
    ("Gambar 2.7 Operasi Pemadaman BLAZE: Pelepasan Fire-Extinguishing Ball",
     "Gambar 2.5 Operasi Pemadaman BLAZE: Pelepasan Fire-Extinguishing Ball"),
    ("Gambar 2.8 Operasi Pemadaman BLAZE: Penyemprotan Water-Based Wetting Agent",
     "Gambar 2.6 Operasi Pemadaman BLAZE: Penyemprotan Water-Based Wetting Agent"),
    ("Gambar 2.13 Arsitektur Pipeline AI Forestcue",
     "Gambar 2.7 Arsitektur Pipeline AI Forestcue"),
    ("Gambar 2.14 Timeline Implementasi",
     "Gambar 2.8 Timeline Implementasi"),
]

requests_rename = []
for old_text, new_text in figure_renames:
    # Find the paragraph
    for p in all_paras3:
        if old_text in p["text"] and p["style"] == "HEADING_4":
            # Replace the old number with new number in the text
            old_number = old_text.split(" ")[1]  # e.g. "2.7"
            new_number = new_text.split(" ")[1]   # e.g. "2.5"
            # Use replaceAllText
            requests_rename.append({
                "replaceAllText": {
                    "containsText": {"text": old_text, "matchCase": True},
                    "replaceText": new_text
                }
            })
            print(f"[RENAME] '{old_text[:50]}' → '{new_text[:50]}'")
            break

# Also update DAFTAR GAMBAR if present
# Check and update references in body text too
for old_text, new_text in figure_renames:
    old_number = old_text.split(" ")[1]
    new_number = new_text.split(" ")[1]
    # Update in-text references like "Gambar 2.7" → "Gambar 2.5"
    requests_rename.append({
        "replaceAllText": {
            "containsText": {"text": f"Gambar {old_number}", "matchCase": True},
            "replaceText": f"Gambar {new_number}"
        }
    })

print(f"\n[BATCH 3] Renaming {len(requests_rename)} figure labels...")
svc.documents().batchUpdate(documentId=DOC_ID, body={"requests": requests_rename}).execute()
print("[BATCH 3] Done.")

print(f"\n[SUCCESS] Bab 2 dipersingkat + gambar direnumber!")
print(f"Link: https://docs.google.com/document/d/{DOC_ID}/edit")
