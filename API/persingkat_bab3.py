#!/usr/bin/env python3
"""
PERSINGKAT BAB 3 — Maksimal 1-2 paragraf per subbab.
Strategi:
1. Delete semua NORMAL_TEXT di bawah tiap heading Bab 3
2. Insert teks baru yang dipersingkat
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
        si = elem.get("startIndex")
        ei = elem.get("endIndex")
        all_paras.append({"idx": i, "si": si, "ei": ei, "style": style, "text": full_text.strip()})

# Dari struktur:
# BAB 3 heading: elem 131 (si:19595)
# 3.1 heading:   elem 132 (si:19613)
# 3.2 heading:   elem 136 (si:21102)
# 3.3 heading:   elem 139 (si:23122)
# DAFTAR PUSTAKA: elem 143 (si:25652)

# ============================================================
# TEKS BARU YANG DIPERSINGKAT
# ============================================================

TEXT_31 = (
    "Forestcue (Forest Rescue Ecosystem) merupakan sistem mitigasi kebakaran hutan terintegrasi berbasis AI, IoT, "
    "GIS, dan teknologi drone yang beroperasi melalui tiga fase: Foresight (deteksi dini), Forestigation "
    "(pemadaman), dan Forestoration (pemulihan ekosistem). Pada fase Foresight, drone VIGIL berpatroli secara "
    "otonom menggunakan fusi kamera thermal-RGB (Dual-Stream YOLOv8) dan jaringan IoT tanah berbasis TEG. Pada "
    "fase Forestigation, drone BLAZE menerapkan strategi pemadaman dua tahap — pelepasan fire-extinguishing ball "
    "MAP untuk surface fire dan koordinasi water injection oleh Satgas Karhutla untuk subsurface smoldering gambut. "
    "Pada fase Forestoration, VIGIL melakukan pemindaian multispektral untuk estimasi kondisi tanah (Random Forest "
    "Regression) dan rekomendasi spesies benih (RF Classifier + AHP-TOPSIS), dilanjutkan penyebaran seed ball "
    "biodegradable oleh BLAZE untuk regenerasi ekosistem."
)

TEXT_32 = (
    "Realisasi Forestcue dilakukan dalam empat tahapan utama dalam kurun waktu 3–4 tahun. Tahap pertama "
    "(6–12 bulan) mencakup riset, perancangan arsitektur sistem, pengembangan model AI, dan validasi empiris "
    "mekanisme two-stage suppression di laboratorium. Tahap kedua (12–18 bulan) meliputi pembuatan prototipe "
    "drone terintegrasi, pengujian sistem deteksi dini, navigasi otonom, mekanisme pelepasan ball MAP, dan "
    "monitoring real-time. Tahap ketiga (1 tahun) adalah kolaborasi dengan KLHK, BNPB, BRIN, Satgas Karhutla, "
    "dan mitra industri untuk uji coba sistem di wilayah percontohan gambut prioritas (Riau atau Kalimantan "
    "Tengah). Tahap keempat (1–2 tahun) mencakup evaluasi kinerja, penyempurnaan teknologi, pelatihan operator, "
    "dan ekspansi bertahap ke wilayah rawan kebakaran lainnya."
)

TEXT_33 = (
    "Dalam jangka panjang, Forestcue berpotensi memberikan dampak positif yang signifikan terhadap lingkungan, "
    "masyarakat, dan pembangunan berkelanjutan. Strategi pemadaman dua tahap berbasis MAP menghindari kontaminasi "
    "logam berat dari aerial retardants konvensional (Schammel dkk., 2024), sementara metode water injection "
    "2× lebih efisien dibanding penyemprotan permukaan (Mulyasih dkk., 2022). Sistem ini mendukung SDGs poin 15 "
    "(Life on Land) melalui pencegahan deforestasi, perlindungan keanekaragaman hayati, dan percepatan pemulihan "
    "ekosistem, serta SDGs poin 13 (Climate Action) dengan menekan emisi karbon akibat kebakaran hutan. Dari sisi "
    "sosial-ekonomi, Forestcue meningkatkan keselamatan petugas dengan meminimalkan paparan langsung di zona api "
    "aktif, menekan biaya logistik pemadaman, mengurangi kerugian ekonomi akibat kebakaran, sekaligus mendorong "
    "inovasi nasional di bidang teknologi lingkungan dan kebencanaan."
)

# ============================================================
# IDENTIFIKASI PARAGRAF YANG AKAN DIDELETE
# ============================================================
def get_normal_text_paras(elem_start, elem_end):
    result = []
    for p in all_paras:
        if p["idx"] >= elem_start and p["idx"] < elem_end:
            if p["style"] == "NORMAL_TEXT" and not p["text"].startswith("[IMAGE:") and p["text"]:
                result.append(p)
    return result

delete_ranges = []

# 3.3 normal text: elem 140-142 (sebelum DAFTAR PUSTAKA di 143)
paras_33 = get_normal_text_paras(140, 143)
for p in paras_33:
    delete_ranges.append((p["si"], p["ei"] - 1, "3.3"))

# 3.2 normal text: elem 137-138 (sebelum 3.3 heading di 139)
paras_32 = get_normal_text_paras(137, 139)
for p in paras_32:
    delete_ranges.append((p["si"], p["ei"] - 1, "3.2"))

# 3.1 normal text: elem 133-135 (sebelum 3.2 heading di 136)
paras_31 = get_normal_text_paras(133, 136)
for p in paras_31:
    delete_ranges.append((p["si"], p["ei"] - 1, "3.1"))

# Sort dari terbesar ke terkecil
delete_ranges.sort(key=lambda x: x[0], reverse=True)

print(f"[INFO] Delete operations: {len(delete_ranges)}")
for dr in delete_ranges:
    print(f"  [{dr[2]}] si={dr[0]}, ei={dr[1]}")

# ============================================================
# BATCH 1: DELETE
# ============================================================
requests_del = []
for si, ei, label in delete_ranges:
    if si < ei:
        requests_del.append({
            "deleteContentRange": {
                "range": {"startIndex": si, "endIndex": ei}
            }
        })

print(f"\n[BATCH 1] Deleting {len(requests_del)} paragraphs...")
svc.documents().batchUpdate(
    documentId=DOC_ID,
    body={"requests": requests_del}
).execute()
print("[BATCH 1] Done.")

# ============================================================
# Re-read dokumen untuk posisi heading yang baru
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
        si = elem.get("startIndex")
        ei = elem.get("endIndex")
        all_paras2.append({"idx": i, "si": si, "ei": ei, "style": style, "text": full_text.strip()})

def find2(keyword):
    for p in all_paras2:
        if keyword in p["text"]:
            return p
    return None

# ============================================================
# BATCH 2: INSERT (dari terbesar ke terkecil)
# ============================================================
def make_insert(index, text):
    return {"insertText": {"location": {"index": index}, "text": text + "\n"}}

requests_ins = []

# 3.3
p33 = find2("3.3 Prediksi Dampak")
if p33:
    idx = p33["ei"]
    requests_ins.append(make_insert(idx, TEXT_33))
    print(f"[INSERT] 3.3 at si={idx}")

# 3.2
p32 = find2("3.2 Cara Realisasi")
if p32:
    idx = p32["ei"]
    requests_ins.append(make_insert(idx, TEXT_32))
    print(f"[INSERT] 3.2 at si={idx}")

# 3.1
p31 = find2("3.1 Gagasan yang Diajukan")
if p31:
    idx = p31["ei"]
    requests_ins.append(make_insert(idx, TEXT_31))
    print(f"[INSERT] 3.1 at si={idx}")

print(f"\n[BATCH 2] Inserting {len(requests_ins)} paragraphs...")
svc.documents().batchUpdate(
    documentId=DOC_ID,
    body={"requests": requests_ins}
).execute()
print("[BATCH 2] Done.")

print(f"\n[SUCCESS] Bab 3 berhasil dipersingkat!")
print(f"Link: https://docs.google.com/document/d/{DOC_ID}/edit")
