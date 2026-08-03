#!/usr/bin/env python3
"""
Edit Google Doc: Update BAB 3 (3.1, 3.2, 3.3) and Daftar Pustaka
to align with two-stage suppression strategy.
Uses deleteContentRange + insertText via batchUpdate.
"""

from google.oauth2 import service_account
from googleapiclient.discovery import build

DOCS_SA = "/home/jundial/KIM26/API/docs.json"
DOC_ID  = open("/home/jundial/KIM26/API/.doc_id").read().strip()

docs_creds = service_account.Credentials.from_service_account_file(
    DOCS_SA, scopes=["https://www.googleapis.com/auth/documents"]
)
svc = build("docs", "v1", credentials=docs_creds)

# ─────────────────────────────────────────────────────────
# Teks lama → teks baru (pasangan replace)
# ─────────────────────────────────────────────────────────

REPLACEMENTS = [

    # ── ELEM 116 — BAB 3.1 Gagasan yang Diajukan ──────────────────────────
    {
        "anchor": "Forestcue (Forest Rescue Ecosystem) merupakan sistem mitigasi kebakaran hutan berbasis smart technology",
        "old": (
            "Forestcue (Forest Rescue Ecosystem) merupakan sistem mitigasi kebakaran hutan berbasis smart technology "
            "yang mengintegrasikan Artificial Intelligence (AI), Internet of Things (IoT), machine learning, Geographic "
            "Information System (GIS), GPS Mapping, thermal camera, dashboard monitoring, dan teknologi drone dalam satu "
            "ekosistem terintegrasi. Sistem ini bekerja secara real-time dan prediktif melalui armada drone otonom "
            "terspesialisasi (UAV Swarm) yang disinergikan dengan jaringan sensor tanah nirkabel berbasis LoRa-Mesh dan "
            "transmisi satelit global, menjalankan tiga fase utama: Foresight, Forestigation, dan Forestoration. Pada fase "
            "Foresight, drone yang dilengkapi thermal camera, sensor IoT, dan GPS Mapping melakukan pemantauan kawasan hutan "
            "untuk mengumpulkan data lingkungan serta mendeteksi anomali sebagai indikasi awal kebakaran. Selanjutnya, fase "
            "Forestigation memanfaatkan drone dengan AI-Based Navigation System untuk bergerak secara otomatis menuju titik "
            "api dan melakukan pemadaman secara cepat dan tepat sasaran. Setelah kebakaran berhasil dikendalikan, fase "
            "Forestoration menggunakan Bio-Drone Seeder AI untuk mendukung pemulihan ekosistem berdasarkan analisis kondisi "
            "lahan, tingkat kerusakan vegetasi, dan data spasial berbasis GIS."
        ),
        "new": (
            "Forestcue (Forest Rescue Ecosystem) merupakan sistem mitigasi kebakaran hutan berbasis smart technology "
            "yang mengintegrasikan Artificial Intelligence (AI), Internet of Things (IoT), machine learning, Geographic "
            "Information System (GIS), GPS Mapping, thermal camera, dashboard monitoring, dan teknologi drone dalam satu "
            "ekosistem terintegrasi. Sistem ini bekerja secara real-time dan prediktif melalui armada drone otonom "
            "terspesialisasi (UAV Swarm) yang disinergikan dengan jaringan sensor tanah nirkabel berbasis LoRa-Mesh dan "
            "transmisi satelit global, menjalankan tiga fase utama: Foresight, Forestigation, dan Forestoration.\n"
            "\n"
            "Pada fase Foresight, drone yang dilengkapi thermal camera, sensor IoT, dan GPS Mapping melakukan pemantauan "
            "kawasan hutan untuk mengumpulkan data lingkungan serta mendeteksi anomali sebagai indikasi awal kebakaran. "
            "Selanjutnya, fase Forestigation menerapkan strategi pemadaman dua tahap (two-stage suppression strategy) yang "
            "membedakan antara kebakaran permukaan (surface fire) dan kebakaran bawah tanah (subsurface smoldering fire) — "
            "sebuah pendekatan yang secara ilmiah direkomendasikan untuk kebakaran lahan gambut (Harrison et al., 2009; "
            "Page et al., 2002). Pada Tahap Pertama, UAV pemadam menjatuhkan fire-extinguishing ball berbahan Mono-Ammonium "
            "Phosphate (MAP) untuk memadamkan spot fire vegetasi permukaan secara presisi, dilanjutkan penyemprotan "
            "water-based wetting agent (Aydin et al., 2019). Pada Tahap Kedua, koordinat hotspot gambut bawah tanah "
            "dikirimkan ke tim darat untuk dieksekusi dengan metode subsurface water injection yang terbukti 2 kali lebih "
            "efisien dibandingkan penyemprotan permukaan (Putra et al., 2022). Setelah kebakaran berhasil dikendalikan, "
            "fase Forestoration menggunakan Bio-Drone Seeder AI untuk mendukung pemulihan ekosistem berdasarkan analisis "
            "kondisi lahan, tingkat kerusakan vegetasi, dan data spasial berbasis GIS."
        ),
    },

    # ── ELEM 119 — BAB 3.2 Cara Realisasi ────────────────────────────────
    {
        "anchor": "Secara garis besar, kelima tahapan strategis pada sub-bab 2.4",
        "old": (
            "Secara garis besar, kelima tahapan strategis pada sub-bab 2.4 dapat dirangkum menjadi empat tahapan utama "
            "dalam pelaksanaannya. Tahap pertama adalah riset dan perancangan sistem selama 6–12 bulan yang mencakup "
            "pengembangan konsep, desain arsitektur sistem, model AI dan machine learning, dashboard monitoring, serta "
            "integrasi sensor IoT, thermal camera, GPS Mapping, dan GIS. Tahap kedua adalah pengembangan dan pengujian "
            "prototipe selama 12–18 bulan, meliputi pembuatan prototipe drone Forestcue yang mengintegrasikan tiga tahapan "
            "kerja (Foresight, Forestigation, dan Forestoration) dalam satu unit, serta pengujian sistem deteksi dini, "
            "navigasi otomatis, dan monitoring data secara real-time. Tahap ketiga adalah kolaborasi dan implementasi awal "
            "selama satu tahun dengan melibatkan KLHK, BNPB, BRIN, Satgas Karhutla, perguruan tinggi, dan mitra industri "
            "untuk mendukung pengembangan teknologi, pendanaan, serta pelaksanaan uji coba awal. Tahap keempat mencakup "
            "evaluasi, optimalisasi, implementasi, dan operasionalisasi sistem secara berkelanjutan selama satu hingga dua "
            "tahun berikutnya, meliputi pemasangan perangkat di kawasan hutan prioritas, pelatihan operator, pengujian "
            "lapangan, evaluasi kinerja, penyempurnaan teknologi, hingga ekspansi ke wilayah rawan kebakaran lainnya. "
            "Dengan dukungan teknologi, infrastruktur, regulasi, dan pendanaan yang memadai, Forestcue diperkirakan dapat "
            "direalisasikan dalam kurun waktu 3–4 tahun."
        ),
        "new": (
            "Secara garis besar, kelima tahapan strategis pada sub-bab 2.4 dapat dirangkum menjadi empat tahapan utama "
            "dalam pelaksanaannya. Tahap pertama adalah riset dan perancangan sistem selama 6–12 bulan yang mencakup "
            "pengembangan konsep, desain arsitektur sistem, model AI dan machine learning, dashboard monitoring, serta "
            "integrasi sensor IoT, thermal camera, GPS Mapping, dan GIS — termasuk validasi empiris mekanisme two-stage "
            "suppression melalui uji laboratorium fire-extinguishing ball berbasis MAP untuk surface fire dan simulasi "
            "subsurface water injection untuk peat smoldering. Tahap kedua adalah pengembangan dan pengujian prototipe "
            "selama 12–18 bulan, meliputi pembuatan prototipe drone Forestcue yang mengintegrasikan tiga tahapan kerja "
            "(Foresight, Forestigation, dan Forestoration) dalam satu unit, serta pengujian sistem deteksi dini, navigasi "
            "otomatis, mekanisme pelepas fire-extinguishing ball, dan monitoring data secara real-time. Pada tahap ini "
            "dilakukan pula pengujian efektivitas ball berbasis MAP terhadap vegetasi gambut permukaan dan integrasi sistem "
            "koordinasi hotspot ke tim injeksi darat. Tahap ketiga adalah kolaborasi dan implementasi awal selama satu "
            "tahun dengan melibatkan KLHK, BNPB, BRIN, Satgas Karhutla, Manggala Agni, perguruan tinggi, dan mitra industri "
            "untuk mendukung pengembangan teknologi, pendanaan, serta pelaksanaan uji coba sistem dua tahap di wilayah "
            "percontohan lahan gambut prioritas (Riau atau Kalimantan Tengah). Tahap keempat mencakup evaluasi, optimalisasi, "
            "implementasi, dan operasionalisasi sistem secara berkelanjutan selama satu hingga dua tahun berikutnya, "
            "meliputi pemasangan perangkat di kawasan hutan prioritas, pelatihan operator dan tim darat injeksi, pengujian "
            "lapangan, evaluasi kinerja sistem dua tahap, penyempurnaan teknologi, hingga ekspansi ke wilayah rawan "
            "kebakaran lainnya. Dengan dukungan teknologi, infrastruktur, regulasi, dan pendanaan yang memadai, Forestcue "
            "diperkirakan dapat direalisasikan dalam kurun waktu 3–4 tahun."
        ),
    },

    # ── ELEM 122 — BAB 3.3 Prediksi Dampak (paragraf 1) ─────────────────
    {
        "anchor": "Dalam jangka panjang, Forestcue berpotensi memberikan dampak positif",
        "old": (
            "Dalam jangka panjang, Forestcue berpotensi memberikan dampak positif terhadap lingkungan, masyarakat, dan "
            "pembangunan berkelanjutan melalui sistem mitigasi kebakaran hutan yang terintegrasi berbasis AI, IoT, machine "
            "learning, GIS, dan teknologi drone. Sistem ini mendukung pencapaian SDGs poin 15 (Life on Land) melalui "
            "pencegahan kebakaran hutan, pengurangan deforestasi, perlindungan habitat satwa liar, pelestarian "
            "keanekaragaman hayati, serta percepatan pemulihan ekosistem pasca kebakaran berbasis data dan teknologi. "
            "Selain itu, Forestcue juga mendukung SDGs poin 13 (Climate Action) dengan menekan emisi karbon akibat "
            "kebakaran hutan melalui deteksi dini dan respons otomatis sehingga kerusakan lingkungan dapat diminimalkan."
        ),
        "new": (
            "Dalam jangka panjang, Forestcue berpotensi memberikan dampak positif terhadap lingkungan, masyarakat, dan "
            "pembangunan berkelanjutan melalui sistem mitigasi kebakaran hutan yang terintegrasi berbasis AI, IoT, machine "
            "learning, GIS, dan teknologi drone. Penerapan strategi pemadaman dua tahap — fire-extinguishing ball berbasis "
            "MAP untuk surface fire dan subsurface water injection untuk smoldering gambut — secara khusus berkontribusi "
            "pada pengurangan dampak ekologis pemadaman. Berbeda dengan penggunaan aerial retardants industri konvensional "
            "yang mengandung logam berat hingga 4–2.880 kali di atas batas aman EPA (Schammel et al., 2024), agen pemadam "
            "berbasis MAP tidak mengandung logam berat persisten sehingga risiko kontaminasi tanah dan air gambut dapat "
            "diminimalkan. Sementara itu, metode subsurface water injection yang membutuhkan hanya 3,81–4,22 L/kg gambut "
            "dengan efisiensi 2 kali lipat dibanding penyemprotan konvensional (Putra et al., 2022) turut mendukung "
            "konservasi sumber daya air di kawasan gambut. Sistem ini mendukung pencapaian SDGs poin 15 (Life on Land) "
            "melalui pencegahan kebakaran hutan, pengurangan deforestasi, perlindungan habitat satwa liar, pelestarian "
            "keanekaragaman hayati, serta percepatan pemulihan ekosistem pasca kebakaran berbasis data dan teknologi. "
            "Selain itu, Forestcue juga mendukung SDGs poin 13 (Climate Action) dengan menekan emisi karbon akibat "
            "kebakaran hutan melalui deteksi dini dan respons otomatis sehingga kerusakan lingkungan dapat diminimalkan."
        ),
    },

    # ── ELEM 123 — BAB 3.3 Prediksi Dampak (paragraf 2) ─────────────────
    {
        "anchor": "Dari aspek sosial dan ekonomi, Forestcue berpotensi meningkatkan efektivitas mitigasi bencana",
        "old": (
            "Dari aspek sosial dan ekonomi, Forestcue berpotensi meningkatkan efektivitas mitigasi bencana, mengurangi "
            "kerugian ekonomi, menekan biaya pemadaman dan rehabilitasi kawasan terdampak, serta meningkatkan keselamatan "
            "petugas dengan mengurangi keterlibatan langsung manusia pada area berisiko tinggi. Pemanfaatan AI, IoT, GIS, "
            "machine learning, dan drone dalam Forestcue juga dapat mendorong perkembangan inovasi nasional di bidang "
            "teknologi lingkungan dan kebencanaan."
        ),
        "new": (
            "Dari aspek sosial dan ekonomi, Forestcue berpotensi meningkatkan efektivitas mitigasi bencana, mengurangi "
            "kerugian ekonomi, menekan biaya pemadaman dan rehabilitasi kawasan terdampak, serta meningkatkan keselamatan "
            "petugas. Pada strategi dua tahap, drone UAV menangani pemadaman surface fire tanpa mengharuskan personel "
            "mendekati zona api aktif, sementara tim darat hanya dikerahkan untuk eksekusi water injection di koordinat "
            "subsurface yang telah dipetakan secara presisi oleh sistem AI — sehingga risiko keselamatan petugas dapat "
            "diminimalkan secara signifikan. Efisiensi operasional juga meningkat karena penggunaan water injection yang "
            "2 kali lebih hemat dibanding penyemprotan konvensional (Putra et al., 2022) berpotensi menurunkan biaya "
            "logistik pemadaman peat fire secara substansial. Pemanfaatan AI, IoT, GIS, machine learning, drone swarm, "
            "dan sistem suppression berlapis dalam Forestcue juga dapat mendorong perkembangan inovasi nasional di bidang "
            "teknologi lingkungan dan kebencanaan."
        ),
    },
]

# ─────────────────────────────────────────────────────────
# Fungsi helper: cari startIndex dan endIndex dari teks lama
# ─────────────────────────────────────────────────────────
def find_element(body, anchor):
    for elem in body:
        if "paragraph" not in elem:
            continue
        text = "".join(
            r.get("textRun", {}).get("content", "")
            for r in elem["paragraph"].get("elements", [])
        )
        if anchor in text:
            return elem.get("startIndex"), elem.get("endIndex") - 1, text
    return None, None, None

# ─────────────────────────────────────────────────────────
# Build batchUpdate requests (process in REVERSE order to
# preserve indices — edit dari bawah ke atas dokumen)
# ─────────────────────────────────────────────────────────
doc  = svc.documents().get(documentId=DOC_ID).execute()
body = doc.get("body", {}).get("content", [])

all_ops = []  # list of (startIndex, endIndex, new_text)

for rep in REPLACEMENTS:
    si, ei, found_text = find_element(body, rep["anchor"])
    if si is None:
        print(f"[WARN] Anchor not found: '{rep['anchor'][:60]}...'")
        continue
    # Verify old text is present (partial match is OK)
    if rep["old"][:100] not in found_text:
        print(f"[WARN] Old text mismatch for anchor: '{rep['anchor'][:60]}'")
        print(f"  Expected: {rep['old'][:80]}")
        print(f"  Found:    {found_text[:80]}")
        continue
    print(f"[OK] Found anchor at [{si}–{ei}]: '{rep['anchor'][:60]}'")
    all_ops.append((si, ei, rep["new"]))

# Sort DESCENDING by startIndex (edit from bottom up)
all_ops.sort(key=lambda x: x[0], reverse=True)

requests = []
for si, ei, new_text in all_ops:
    requests.append({"deleteContentRange": {"range": {"startIndex": si, "endIndex": ei}}})
    requests.append({"insertText": {"location": {"index": si}, "text": new_text}})

if not requests:
    print("[ERROR] No valid replacements found.")
    exit(1)

print(f"\n[UPDATING] Sending {len(requests)} operations to Docs API...")
result = svc.documents().batchUpdate(
    documentId=DOC_ID,
    body={"requests": requests}
).execute()
print(f"[SUCCESS] {len(result.get('replies', []))} operations applied.")
print(f"  URL: https://docs.google.com/document/d/{DOC_ID}/edit")
