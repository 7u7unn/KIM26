#!/usr/bin/env python3
"""
Koreksi dua isu di dokumen Forestcue:
  1. Hapus semua referensi satellite backhaul (Iridium, Starlink) →
     Ganti dengan arsitektur LoRa Mesh Chain (relay node-ke-node ke GCS)
  2. Hapus klaim "uji coba/uji lapangan di Riau/Kalimantan" →
     Dataset diambil dari wilayah tersebut, BUKAN lokasi uji coba Forestcue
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

def find_para(keyword):
    for elem in body:
        if "paragraph" not in elem: continue
        t = "".join(r.get("textRun",{}).get("content","")
                    for r in elem["paragraph"].get("elements",[]))
        if keyword in t:
            return {"si": elem["startIndex"], "ei": elem["endIndex"], "text": t}
    return None

# ─────────────────────────────────────────────────────────────────────────────
# TARGET 1: Pendahuluan (si≈4162) — ada "satellite backhaul" di deskripsi sistem
# Kalimat: "...menggunakan satellite backhaul..."
# ─────────────────────────────────────────────────────────────────────────────
t_intro = find_para("Forestcue beroperasi melalui tiga fase utama yang terintegrasi")

# ─────────────────────────────────────────────────────────────────────────────
# TARGET 2: Foresight XGBoost (si≈13723) — "hutan gambut Sumatera dan Kalimantan"
# Ini DATASET, bukan uji coba → OK, hanya perlu pastikan framing "dataset dari..."
# ─────────────────────────────────────────────────────────────────────────────
t_foresight_risk = find_para("Subsistem 1 \u2014 Peta Risiko Kebakaran")

# ─────────────────────────────────────────────────────────────────────────────
# TARGET 3: YOLOv8 dataset sentence (si≈15988) — "uji lapangan Forestcue di Riau/Kalimantan"
# → Harus diubah: bukan uji lapangan Forestcue di sana
# ─────────────────────────────────────────────────────────────────────────────
t_yolo_dataset = find_para("citra termal drone yang dikumpulkan selama uji lapangan Forestcue di Riau")

# ─────────────────────────────────────────────────────────────────────────────
# TARGET 4: CA+ConvLSTM paragraph (si≈18699) — "menggantikan model ... satelit"
# ─────────────────────────────────────────────────────────────────────────────
t_caconvlstm = find_para("Prediksi Penyebaran Api (Cellular Automata + ConvLSTM Hybrid)")

# ─────────────────────────────────────────────────────────────────────────────
# TARGET 5: Forestoration RF scan dataset (si≈23988) — "uji lapangan di Riau/Kalteng"
# ─────────────────────────────────────────────────────────────────────────────
t_forestor_scan = find_para("Tahap A \u2014 Estimasi Kondisi Tanah (Random Forest Regression)")

# ─────────────────────────────────────────────────────────────────────────────
# TARGET 6: Forestoration MCDM paragraph (si≈24983) — "uji coba aerial seeding Forestcue fase Tahap 3"
# ─────────────────────────────────────────────────────────────────────────────
t_forestor_mcdm = find_para("Tahap B \u2014 Rekomendasi Spesies Benih (Random Forest Classifier + MCDM AHP-TOPSIS)")

# ─────────────────────────────────────────────────────────────────────────────
# TARGET 7: IoT section (si≈28349) — "Iridium SBD atau Starlink" satellite backhaul
# ─────────────────────────────────────────────────────────────────────────────
t_iot = find_para("Jaringan Sensor IoT Mandiri (Self-Sustainable Ground IoT Network)")

# ─────────────────────────────────────────────────────────────────────────────
# TARGET 8: Langkah Strategis (si≈36957) — "uji keandalan transmisi satelit"
# ─────────────────────────────────────────────────────────────────────────────
t_langkah = find_para("Sistem mulai diterapkan pada wilayah percontohan lahan gambut prioritas")

# ─────────────────────────────────────────────────────────────────────────────
# TARGET 9: BAB 3 Kesimpulan — "satelit" dan klaim uji coba di beberapa tempat
# ─────────────────────────────────────────────────────────────────────────────
t_bab3_kesimpulan = find_para("Forestcue (Forest Rescue Ecosystem) merupakan sistem mitigasi kebakaran hutan berbasis smart technology")

# ─────────────────────────────────────────────────────────────────────────────
# TARGET 10: BAB 3.2 Cara Realisasi — "Riau atau Kalimantan" uji coba
# ─────────────────────────────────────────────────────────────────────────────
t_bab3_realisasi = find_para("Secara garis besar, kelima tahapan strategis pada sub-bab 2.4")

print("[CHECK] Semua target paragraf:")
targets_list = [
    ("intro", t_intro),
    ("foresight_risk", t_foresight_risk),
    ("yolo_dataset", t_yolo_dataset),
    ("caconvlstm", t_caconvlstm),
    ("forestor_scan", t_forestor_scan),
    ("forestor_mcdm", t_forestor_mcdm),
    ("iot", t_iot),
    ("langkah", t_langkah),
    ("bab3_kesimpulan", t_bab3_kesimpulan),
    ("bab3_realisasi", t_bab3_realisasi),
]
for name, t in targets_list:
    if t: print(f"  \u2705 {name}: si={t['si']}, ei={t['ei']}")
    else: print(f"  \u274c {name}: NOT FOUND")


# ══════════════════════════════════════════════════════════════════════════════
# TEKS-TEKS BARU
# ══════════════════════════════════════════════════════════════════════════════

# ── 1. INTRO: ganti "satellite backhaul" dengan topologi LoRa chain ──────────
# Kita pakai replaceAllText karena lebih aman untuk kalimat pendek
# (Bagian ini akan ditangani dengan replaceAllText di bawah)

# ── 7. IOT SECTION (penggantian utama satellite backhaul) ────────────────────
NEW_IOT = (
    "Jaringan Sensor IoT Mandiri (Self-Sustainable Ground IoT Network). Node sensor ground-level dipasang "
    "di area prioritas karhutla untuk mendeteksi indikasi kebakaran gambut bawah permukaan yang tidak "
    "terjangkau kamera termal drone akibat kepadatan kanopi. Setiap node dilengkapi: (1) Sensor gas CO/CO\u2082 "
    "\u2014 smoldering gambut menghasilkan konsentrasi karbon monoksida 10\u2013100 kali lebih tinggi dari kondisi "
    "normal sebelum api muncul di permukaan, menjadikan sensor gas sebagai sistem early-warning yang jauh "
    "lebih sensitif dibanding thermal imaging untuk deteksi peat fire sub-kanopi; (2) Sensor suhu dan "
    "kelembaban gambut \u2014 untuk memantau kadar air muka gambut sebagai indikator kerawanan kebakaran "
    "subsurface; serta (3) Modul komunikasi LoRaWAN \u2014 protokol komunikasi nirkabel hemat daya jarak "
    "jauh yang terbukti andal di lingkungan hutan lebat dengan packet reception rate >90% (LoRa-Mesh, 2025).\n"
    "\n"
    "Arsitektur jaringan IoT Forestcue menggunakan topologi rantai LoRa (LoRa Chain Relay) sebagai "
    "backbone komunikasi satu-satunya. Karena hutan pedalaman tidak memiliki infrastruktur seluler (4G/5G), "
    "seluruh transmisi data mengandalkan sifat long-range LoRa (frekuensi 915 MHz / 433 MHz, jangkauan "
    "1\u201315 km per hop dalam kondisi LOS atau semi-LOS). Setiap node sensor bertindak sekaligus sebagai "
    "relay forwarding: data dari node paling jauh diteruskan hop-demi-hop layaknya rantai \u2014 node A "
    "meneruskan ke node B, node B ke node C, dan seterusnya, hingga data akhirnya mencapai gateway LoRa "
    "yang terletak di homebase atau titik terdekat dengan GCS. Gateway LoRa di homebase kemudian "
    "meneruskan data ke GCS melalui koneksi lokal (WiFi atau kabel LAN). Arsitektur rantai ini menghilangkan "
    "kebutuhan infrastruktur satelit eksternal dan menjaga biaya operasional tetap rendah, sebagaimana "
    "divalidasi oleh studi LoRa-Mesh di lingkungan hutan lebat yang mencapai packet reception rate >90% "
    "dengan jarak 1\u20133 km per node (LoRa-Mesh Forest Fire Monitoring, MDPI 2025). Node-node ini juga "
    "dapat menjadi relay bagi sinyal kendali dari GCS ke VIGIL dan BLAZE saat beroperasi jauh di dalam "
    "hutan di luar jangkauan radio langsung."
)

# ── 8. LANGKAH STRATEGIS: ganti kalimat tentang uji coba lokasi + satelit ──
NEW_LANGKAH = (
    "Sistem mulai diterapkan pada wilayah percontohan lahan gambut prioritas dengan mendirikan jaringan "
    "sensor LoRa Chain Relay di lapangan dan menguji keandalan transmisi data node-ke-node dalam kondisi "
    "asap pekat karhutla. Pada fase ini, Forestcue mengurus izin terbang otonom (BVLOS) sesuai regulasi "
    "Kemenhub PM 37/2020 dan standar CASR Part 107, serta melakukan koordinasi dengan BRGM untuk "
    "menyelaraskan peta restorasi gambut nasional dengan rencana aerial seeding Forestcue."
)

# ── 3. YOLO DATASET: ganti kalimat "uji lapangan Forestcue di Riau/Kalimantan" ──
NEW_YOLO_DATASET = (
    "(ii) citra termal drone dari dataset publik dan repositori penelitian kebakaran hutan di kawasan "
    "gambut Indonesia (Sumatera, Kalimantan) yang tersedia secara open-source;"
)

# ══════════════════════════════════════════════════════════════════════════════
# FORESIGHT RISK — ganti "gambut Sumatera dan Kalimantan" → lebih jelas dataset
# ══════════════════════════════════════════════════════════════════════════════
NEW_FORESIGHT_RISK = None  # Akan pakai replaceAllText untuk kalimat spesifik

# ══════════════════════════════════════════════════════════════════════════════
# FORESTORATION SCAN: ganti dataset "uji lapangan di Riau/Kalteng"
# ══════════════════════════════════════════════════════════════════════════════
# Kalimat lama: "citra multispektral drone yang dikumpulkan selama uji lapangan di Riau/Kalteng"
# Kalimat baru: "citra multispektral drone dari dataset penelitian UAV multispektral open-source"

# ══════════════════════════════════════════════════════════════════════════════
# MCDM: ganti "uji coba aerial seeding Forestcue fase Tahap 3"
# Kalimat lama: "hasil survei lapangan uji coba aerial seeding Forestcue fase Tahap 3"
# Kalimat baru: "data publikasi aerial seeding tropis dari literatur ilmiah"
# ══════════════════════════════════════════════════════════════════════════════

# ══════════════════════════════════════════════════════════════════════════════
# KONSOLIDASI: batch replaceAllText untuk semua kalimat pendek
# + batchUpdate delete+insert untuk paragraf panjang
# ══════════════════════════════════════════════════════════════════════════════

replace_requests = []

# ── replaceAllText #1: "satellite backhaul (Iridium SBD atau Starlink)" di intro ──
replace_requests.append({
    "replaceAllText": {
        "containsText": {"text": "satellite backhaul (Iridium SBD atau Starlink)", "matchCase": True},
        "replaceText": "jaringan LoRa Chain Relay"
    }
})

# ── replaceAllText #2: versi lain satellite backhaul ──
replace_requests.append({
    "replaceAllText": {
        "containsText": {"text": "satellite backhaul\n(Iridium SBD atau Starlink)", "matchCase": False},
        "replaceText": "jaringan LoRa Chain Relay"
    }
})

# ── replaceAllText #3: "Iridium SBD atau Starlink" standalone ──
replace_requests.append({
    "replaceAllText": {
        "containsText": {"text": "Iridium SBD atau Starlink", "matchCase": True},
        "replaceText": "gateway LoRa di homebase"
    }
})
replace_requests.append({
    "replaceAllText": {
        "containsText": {"text": "Iridium/Starlink", "matchCase": True},
        "replaceText": "gateway LoRa"
    }
})
replace_requests.append({
    "replaceAllText": {
        "containsText": {"text": "Iridium SBD/Starlink", "matchCase": True},
        "replaceText": "gateway LoRa di homebase"
    }
})

# ── replaceAllText #4: "transmisi satelit" di langkah strategis + bab3 ──
replace_requests.append({
    "replaceAllText": {
        "containsText": {"text": "transmisi satelit", "matchCase": True},
        "replaceText": "transmisi LoRa relay"
    }
})

# ── replaceAllText #5: YOLOv8 dataset kalimat pendek ──
replace_requests.append({
    "replaceAllText": {
        "containsText": {
            "text": "citra termal drone yang dikumpulkan selama uji lapangan Forestcue di Riau/Kalimantan;",
            "matchCase": True
        },
        "replaceText": (
            "citra termal drone dari dataset penelitian kebakaran hutan gambut Indonesia "
            "(Sumatera/Kalimantan) yang tersedia dalam repositori publik;"
        )
    }
})

# ── replaceAllText #6: Foresight risk — "gambut Sumatera dan Kalimantan" (dataset) ──
replace_requests.append({
    "replaceAllText": {
        "containsText": {
            "text": "akurasi ~94,8% dalam pemodelan kerawanan kebakaran gambut Sumatera dan Kalimantan",
            "matchCase": True
        },
        "replaceText": (
            "akurasi ~94,8% dalam pemodelan kerawanan kebakaran gambut di wilayah Sumatera dan "
            "Kalimantan berdasarkan data historis FIRMS dan SiPongi+"
        )
    }
})

# ── replaceAllText #7: CA-ConvLSTM — dataset "Sumatera dan Kalimantan 2015–2024" OK, hanya pastikan framing ──
replace_requests.append({
    "replaceAllText": {
        "containsText": {
            "text": "sekuens citra multitemporal Sentinel-2 (resolusi 10 m) dari area karhutla Sumatera dan Kalimantan 2015\u20132024;",
            "matchCase": True
        },
        "replaceText": (
            "sekuens citra multitemporal Sentinel-2 (resolusi 10 m) dari dataset historis area karhutla "
            "Sumatera dan Kalimantan 2015\u20132024 yang diunduh dari Copernicus Open Access Hub;"
        )
    }
})

# ── replaceAllText #8: Forestoration scan — "uji lapangan di Riau/Kalteng" ──
replace_requests.append({
    "replaceAllText": {
        "containsText": {
            "text": "citra multispektral drone (band Red, Green, Blue, RedEdge, NIR) yang dikumpulkan selama uji lapangan di Riau/Kalteng;",
            "matchCase": True
        },
        "replaceText": (
            "citra multispektral drone (band Red, Green, Blue, RedEdge, NIR) dari dataset penelitian "
            "UAV multispektral lahan gambut Indonesia yang tersedia secara publik (studi lapangan BRG/BRGM "
            "di Sumatera dan Kalimantan);"
        )
    }
})

# ── replaceAllText #9: MCDM — "uji coba aerial seeding Forestcue fase Tahap 3" ──
replace_requests.append({
    "replaceAllText": {
        "containsText": {
            "text": "hasil survei lapangan uji coba aerial seeding Forestcue fase Tahap 3",
            "matchCase": True
        },
        "replaceText": "data publikasi aerial seeding tropis dari literatur ilmiah (Rajan et al., 2026; Shteto et al., 2025)"
    }
})

# ── replaceAllText #10: Bab 3 Kesimpulan — "satelit" dalam deskripsi sistem ──
replace_requests.append({
    "replaceAllText": {
        "containsText": {
            "text": "transmisi satelit global",
            "matchCase": True
        },
        "replaceText": "jaringan LoRa Chain Relay"
    }
})

# ── replaceAllText #11: Bab 3.2 Realisasi — "Riau atau Kalimantan" sebagai lokasi uji ──
replace_requests.append({
    "replaceAllText": {
        "containsText": {
            "text": "dilakukan pengujian sistem di lahan gambut prioritas baik di Sumatera maupun Kalimantan",
            "matchCase": True
        },
        "replaceText": "dilakukan pengujian sistem di lahan gambut prioritas yang diidentifikasi berdasarkan peta kerawanan Forestcue"
    }
})
replace_requests.append({
    "replaceAllText": {
        "containsText": {"text": "uji coba Forestcue di lapangan", "matchCase": True},
        "replaceText": "pengujian lapangan sistem Forestcue"
    }
})

# ─────────────────────────────────────────────────────────────────────────────
# EKSEKUSI BATCH 1: replaceAllText (aman, tidak menggeser indeks)
# ─────────────────────────────────────────────────────────────────────────────
print(f"\n[BATCH 1] Menjalankan {len(replace_requests)} replaceAllText operations...")
result1 = svc.documents().batchUpdate(
    documentId=DOC_ID, body={"requests": replace_requests}
).execute()
replaced_counts = [r.get("replaceAllText", {}).get("occurrencesChanged", 0)
                   for r in result1.get("replies", [])]
print(f"  Occurrences changed per operation: {replaced_counts}")
print(f"  Total replacements: {sum(replaced_counts)}")

# ─────────────────────────────────────────────────────────────────────────────
# BATCH 2: Ganti paragraf IoT panjang (delete + insert)
# Perlu reload dokumen untuk mendapat indeks terbaru setelah replaceAllText
# ─────────────────────────────────────────────────────────────────────────────
print("\n[RELOAD] Memuat ulang dokumen untuk indeks terbaru...")
doc2 = svc.documents().get(documentId=DOC_ID).execute()
body2 = doc2.get("body", {}).get("content", [])

def find_para2(keyword):
    for elem in body2:
        if "paragraph" not in elem: continue
        t = "".join(r.get("textRun",{}).get("content","")
                    for r in elem["paragraph"].get("elements",[]))
        if keyword in t:
            return {"si": elem["startIndex"], "ei": elem["endIndex"], "text": t}
    return None

t_iot2 = find_para2("Jaringan Sensor IoT Mandiri (Self-Sustainable Ground IoT Network)")
t_langkah2 = find_para2("Sistem mulai diterapkan pada wilayah percontohan lahan gambut prioritas")

print(f"  IoT section: {bool(t_iot2)} si={t_iot2['si'] if t_iot2 else 'N/A'}")
print(f"  Langkah section: {bool(t_langkah2)} si={t_langkah2['si'] if t_langkah2 else 'N/A'}")

batch2_requests = []

# Susun dari indeks besar ke kecil
targets2 = []
if t_iot2: targets2.append(("IoT", t_iot2, NEW_IOT))
if t_langkah2: targets2.append(("Langkah", t_langkah2, NEW_LANGKAH))
targets2.sort(key=lambda x: x[1]["si"], reverse=True)

for name, target, new_text in targets2:
    si = target["si"]
    ei = target["ei"] - 1
    print(f"  [QUEUE] {name}: delete {si}-{ei} ({ei-si} chars), insert {len(new_text)} chars")
    batch2_requests.append({"deleteContentRange": {"range": {"startIndex": si, "endIndex": ei}}})
    batch2_requests.append({"insertText": {"location": {"index": si}, "text": new_text}})

if batch2_requests:
    print(f"\n[BATCH 2] Menjalankan {len(batch2_requests)} delete+insert operations...")
    result2 = svc.documents().batchUpdate(
        documentId=DOC_ID, body={"requests": batch2_requests}
    ).execute()
    print(f"  {len(result2.get('replies',[]))} operations applied.")

# ─────────────────────────────────────────────────────────────────────────────
# VERIFIKASI FINAL
# ─────────────────────────────────────────────────────────────────────────────
print("\n[VERIFY FINAL]")
doc3 = svc.documents().get(documentId=DOC_ID).execute()
all_text = ""
for elem in doc3.get("body",{}).get("content",[]):
    if "paragraph" not in elem: continue
    all_text += "".join(r.get("textRun",{}).get("content","")
                        for r in elem["paragraph"].get("elements",[]))

checks_must_absent = {
    "Iridium SBD": "Iridium SBD",
    "Starlink": "Starlink",
    "satellite backhaul": "satellite backhaul",
    "uji lapangan Forestcue di Riau": "uji lapangan Forestcue di Riau",
    "uji coba aerial seeding Forestcue fase Tahap 3": "uji coba aerial seeding Forestcue fase Tahap 3",
}
checks_must_present = {
    "LoRa Chain Relay": "LoRa Chain Relay",
    "relay forwarding": "relay forwarding",
    "hop-demi-hop": "hop-demi-hop",
    "gateway LoRa di homebase": "gateway LoRa di homebase",
    "dataset historis area karhutla": "dataset historis area karhutla",
}

print("  HARUS TIDAK ADA:")
for name, kw in checks_must_absent.items():
    found = kw in all_text
    print(f"    {'❌ MASIH ADA' if found else '✅ Sudah dihapus'}: {name}")

print("  HARUS ADA:")
for name, kw in checks_must_present.items():
    found = kw in all_text
    print(f"    {'✅ Terkonfirmasi' if found else '❌ TIDAK DITEMUKAN'}: {name}")

print(f"\nURL: https://docs.google.com/document/d/{DOC_ID}/edit")
