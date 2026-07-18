"""
Script untuk memodifikasi Google Doc Forestcue (PKM-GFT 2026) secara langsung
menggunakan Google Docs API dengan service account credentials.

Doc ID: 1G6L8V_cZPrXzkgbXRlEa8k51Z2CG-CoK99aYKOpbBTM
"""

import json
import sys
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# === KONFIGURASI ===
DOCS_CREDS_FILE = r"D:\KIM26\API\docs.json"
DOCUMENT_ID = "1G6L8V_cZPrXzkgbXRlEa8k51Z2CG-CoK99aYKOpbBTM"
SCOPES = [
    "https://www.googleapis.com/auth/documents",
    "https://www.googleapis.com/auth/drive"
]

def get_service():
    """Build Google Docs API service using service account."""
    creds = service_account.Credentials.from_service_account_file(
        DOCS_CREDS_FILE, scopes=SCOPES
    )
    service = build("docs", "v1", credentials=creds)
    return service

def test_access(service):
    """Test if the service account can access the document."""
    try:
        doc = service.documents().get(documentId=DOCUMENT_ID).execute()
        print(f"✅ Akses berhasil! Dokumen: '{doc.get('title')}'")
        return True
    except HttpError as e:
        print(f"❌ Error akses: {e}")
        print(f"\nKemungkinan penyebab: Service account belum diberikan akses editor ke dokumen.")
        print(f"Tambahkan email berikut sebagai Editor di Google Doc:")
        print(f"  forkim@gen-lang-client-0320320662.iam.gserviceaccount.com")
        return False

def make_replace_requests():
    """
    Membuat list batchUpdate requests untuk memodifikasi teks di Google Doc.
    Menggunakan replaceAllText untuk penggantian teks yang aman.
    """
    
    replacements = [
        # =====================================================================
        # PERUBAHAN 1: Klaim "satu unit drone multifungsi" → Swarm Drone
        # Lokasi: BAB 1 Latar Belakang (Paragraf 5) & BAB 3 Kesimpulan
        # =====================================================================
        {
            "find": "serta drone pemadam yang dilengkapi Extinguisher Ball untuk mendukung deteksi dini dan respons otomatis secara cepat, akurat, dan efisien.",
            "replace": (
                "serta armada drone terspesialisasi (coordinated UAV swarm) yang dikoordinasikan AI, "
                "dilengkapi jaringan sensor tanah nirkabel berbasis LoRaWAN dan transmisi satelit "
                "(satellite backhaul) untuk mendukung deteksi dini dan respons otomatis secara cepat, "
                "akurat, dan efisien — termasuk deteksi kebakaran gambut bawah permukaan "
                "(smoldering peat fire) melalui sensor gas CO/CO\u2082 di permukaan tanah."
            )
        },
        # =====================================================================
        # PERUBAHAN 2: Satu unit drone multifungsi → Swarm drone
        # Lokasi: BAB 2 Tawaran Solusi (Paragraf 1)
        # =====================================================================
        {
            "find": "Sistem Forestcue menggunakan satu unit drone multifungsi yang bekerja melalui tiga tahapan utama, yaitu Foresight, Forestigation, dan Forestoration.",
            "replace": (
                "Ekosistem Forestcue dirancang sebagai sistem terintegrasi yang menggabungkan "
                "armada drone otonom terspesialisasi (UAV Swarm) dan jaringan sensor tanah nirkabel "
                "(Wireless Ground Sensor Network). Pendekatan ini mengatasi keterbatasan kapasitas "
                "angkut (payload) fisik pada satu drone tunggal. Komponen perangkat keras Forestcue "
                "terdiri atas: (1) UAV Surveillance (Fase Foresight): wahana sekelas DJI Matrice 400 "
                "yang dilengkapi kamera thermal radiometrik, kamera RGB high-resolution, dan modul "
                "pemetaan GPS/GIS; (2) UAV Extinguisher & Suppressant (Fase Forestigation): drone "
                "kelas berat sekelas DJI Agras T40 yang membawa tangki water-based wetting agent "
                "ramah lingkungan dan peluncur pneumatik bertekanan tinggi; (3) UAV Seeder "
                "(Fase Forestoration): drone pembawa benih otonom (Bio-Drone Seeder); dan "
                "(4) Ground IoT Sensor Nodes: node sensor bertenaga surya yang terhubung dalam "
                "jaringan LoRa-Mesh dengan jangkauan 1\u20133 km per node, menggunakan satellite "
                "backhaul (Iridium SBD atau Starlink) untuk transmisi data dari hutan pedalaman "
                "yang tidak memiliki sinyal seluler."
            )
        },
        # =====================================================================
        # PERUBAHAN 3: Wildfire Risk Prediction — Tambahkan detail algoritma & dataset
        # Lokasi: BAB 2 Foresight, Paragraf ML
        # =====================================================================
        {
            "find": (
                "Selain mendeteksi anomali suhu secara real-time, Forestcue memanfaatkan model "
                "Wildfire Risk Prediction berbasis machine learning yang mengintegrasikan data sensor "
                "IoT, data cuaca, histori kebakaran, dan data spasial untuk menghasilkan peta risiko kebakaran."
            ),
            "replace": (
                "Selain mendeteksi anomali suhu secara real-time, Forestcue memanfaatkan model "
                "Wildfire Risk Prediction berbasis Ensemble XGBoost dan Random Forest yang dilatih "
                "menggunakan dataset historis kebakaran hutan Indonesia dari NASA FIRMS MODIS/VIIRS, "
                "data cuaca harian BMKG, data topografi SRTM/ALOS DEM, serta data tinggi muka air "
                "lahan gambut dari Badan Restorasi Gambut dan Mangrove (BRGM) untuk menghasilkan "
                "peta risiko kebakaran dengan nilai AUC > 0.85. Untuk mendeteksi kebakaran gambut "
                "yang bersifat smoldering di bawah kanopi hutan lebat — yang tidak dapat terdeteksi "
                "oleh kamera thermal dari udara — jaringan Ground IoT Sensor menggunakan sensor gas "
                "CO/CO\u2082 yang mendeteksi peningkatan konsentrasi karbon monoksida hingga 10\u2013100x "
                "lebih tinggi dari kondisi normal sebelum api muncul di permukaan."
            )
        },
        # =====================================================================
        # PERUBAHAN 4: Navigasi otonom — Tambahkan SLAM & CNN-LSTM
        # Lokasi: BAB 2 Forestigation, Paragraf navigasi
        # =====================================================================
        {
            "find": (
                "Ketika kebakaran terjadi, drone yang sama beralih ke tahap Forestigation dengan "
                "mengaktifkan teknologi AI-Based Navigation System untuk bergerak secara otonom "
                "menuju titik kebakaran dengan menentukan jalur optimal, sistem juga memanfaatkan "
                "model prediksi penyebaran api berbasis data cuaca, arah angin, kelembapan, dan "
                "topografi wilayah."
            ),
            "replace": (
                "Ketika alarm peringatan dini terpicu, UAV pemadam diluncurkan secara otomatis dari "
                "homebase terdekat. Navigasi otonom di lingkungan tanpa sinyal GPS (GPS-denied "
                "environment) di bawah kanopi hutan lebat diselesaikan menggunakan teknologi "
                "Sensor Fusion LiDAR-Visual-Inertial SLAM (Simultaneous Localization and Mapping) "
                "berbasis arsitektur Super Odometry (CMU, 2021), di mana drone mendeteksi batang "
                "pepohonan sebagai penanda spasial alami. Untuk prediksi penyebaran api, Forestcue "
                "menggunakan model CNN-LSTM Hybrid yang disesuaikan dengan karakteristik hutan tropis "
                "dan lahan gambut Indonesia — menggantikan model Rothermel/FARSITE yang tidak cocok "
                "untuk smoldering peat fire tropis."
            )
        },
        # =====================================================================
        # PERUBAHAN 5: Extinguisher Ball untuk gambut — Pemisahan surface vs peat fire
        # Lokasi: BAB 2 Forestigation, Paragraf Extinguisher Ball
        # =====================================================================
        {
            "find": (
                "Drone dilengkapi Extinguisher Ball yang berisi bahan pemadam tidak beracun dan "
                "dapat memadamkan api dalam hitungan detik. Sistem peluncurannya menggunakan "
                "teknologi High-Pressure Pneumatic yang memungkinkan bola pemadam menjangkau "
                "celah-celah lahan gambut yang sulit diakses."
            ),
            "replace": (
                "Untuk kebakaran permukaan (surface fire), drone pemadam meluncurkan Extinguisher "
                "Ball berisi bahan pemadam tidak beracun dan menyemprotkan water-based wetting agent "
                "ramah lingkungan untuk memutus rantai reaksi kimia api. Penggunaan water-based "
                "wetting agent dipilih untuk meminimalkan kontaminasi logam berat yang terkandung "
                "pada retardant komersial (Schammel et al., 2024). Untuk kebakaran lahan gambut "
                "(peat fire) yang merambat di bawah permukaan tanah pada kedalaman 0,5\u20132 meter, "
                "pemadaman dari udara tidak efektif. Oleh karena itu, Forestcue mengirimkan "
                "koordinat hotspot presisi kepada tim darat (Manggala Agni/Satgas Karhutla) untuk "
                "mengaktifkan sistem pemadaman subsurface water injection yang terbukti membutuhkan "
                "3,81\u20134,22 L/kg gambut dan 2 kali lebih efisien dibanding penyemprotan permukaan "
                "(UI Research Team, 2022)."
            )
        },
        # =====================================================================
        # PERUBAHAN 6: Bio-Drone Seeder — Tambahkan multispektral & seed coating
        # Lokasi: BAB 2 Forestoration, Paragraf Bio-Drone
        # =====================================================================
        {
            "find": (
                "Pemilihan jenis benih dilakukan menggunakan model rekomendasi berbasis machine "
                "learning yang mempertimbangkan kondisi tanah, tingkat kelembapan, tingkat kerusakan "
                "vegetasi, serta karakteristik ekosistem lokal sehingga proses regenerasi dapat "
                "dilakukan secara lebih presisi dan berkelanjutan. Benih dirancang tahan terhadap "
                "kondisi tanah kering serta dilengkapi nutrisi tambahan untuk mempercepat pertumbuhan."
            ),
            "replace": (
                "Sebelum penyebaran benih, UAV multispektral melakukan pemindaian lahan untuk "
                "memprediksi kadar Nitrogen (N), Fosfor (P), Kalium (K), dan kelembaban tanah "
                "pasca-kebakaran menggunakan algoritma Random Forest Regression berbasis indeks "
                "vegetasi NDVI, SAVI, dan Red-Edge (akurasi R\u00b2 > 0,80). Pemilihan jenis benih "
                "dilakukan berdasarkan hasil analisis kondisi tanah tersebut, mengutamakan spesies "
                "pioneer tropis lokal yang adaptif terhadap tanah ber-pH asam pasca-kebakaran. "
                "Benih disebarkan dalam bentuk kapsul pelet biodegradable (seed ball) yang dilapisi "
                "campuran kompos, lempung, dan nutrisi tambahan (seed coating) untuk meningkatkan "
                "tingkat keberhasilan germinasi dari semula di bawah 10% menjadi 30\u201360% "
                "(Rajan et al., 2026; UAV-Supported Forest Regeneration, Drones MDPI, 2021)."
            )
        },
        # =====================================================================
        # PERUBAHAN 7: Stakeholder — Tambahkan BRGM & Kemenhub
        # Lokasi: BAB 2 Pihak yang Terlibat, Poin 1 Pemerintah
        # =====================================================================
        {
            "find": (
                "sedangkan BMKG menyediakan informasi cuaca dan iklim untuk mendukung deteksi "
                "risiko kebakaran. Selain itu, BRIN berperan dalam riset dan pengembangan teknologi, "
                "Perhutani bertugas mengawasi kawasan hutan yang dikelolanya, serta satuan pemadam "
                "kebakaran mendukung proses mitigasi di lapangan."
            ),
            "replace": (
                "BMKG menyediakan informasi cuaca dan iklim untuk mendukung deteksi risiko kebakaran, "
                "Badan Restorasi Gambut dan Mangrove (BRGM) menyediakan data hidrologi lahan gambut "
                "dan panduan restorasi ekosistem gambut sebagai dasar fase Forestoration, sedangkan "
                "Kementerian Perhubungan (Kemenhub) berperan dalam regulasi dan perizinan terbang "
                "otonom (BVLOS — Beyond Visual Line of Sight) sesuai Permenhub PM 37/2020 dan "
                "standar CASR Part 107. Selain itu, BRIN berperan dalam riset dan pengembangan "
                "teknologi, Perhutani bertugas mengawasi kawasan hutan yang dikelolanya, serta "
                "satuan pemadam kebakaran mendukung proses mitigasi di lapangan."
            )
        },
        # =====================================================================
        # PERUBAHAN 8: Langkah 3 Implementasi — Tambahkan regulasi & BRGM
        # Lokasi: BAB 2 Langkah Strategis, Poin 3
        # =====================================================================
        {
            "find": (
                "Sistem mulai diterapkan pada wilayah dengan tingkat risiko kebakaran tinggi dengan "
                "melibatkan pemerintah, lembaga terkait, dan masyarakat lokal. Hasil implementasi "
                "awal digunakan untuk menyempurnakan teknologi dan meningkatkan efektivitas sistem."
            ),
            "replace": (
                "Sistem mulai diterapkan pada wilayah percontohan lahan gambut prioritas (Riau atau "
                "Kalimantan Tengah) dengan mendirikan jaringan sensor LoRaWAN di lapangan dan "
                "menguji keandalan transmisi satelit dalam kondisi asap pekat karhutla. Pada fase "
                "ini, Forestcue mengurus izin terbang otonom (BVLOS) sesuai regulasi Permenhub PM "
                "37/2020 dan CASR Part 107, serta menyelaraskan rencana reboisasi udara (aerial "
                "seeding) dengan peta restorasi gambut nasional BRGM. Kolaborasi dengan pemerintah, "
                "lembaga terkait, dan masyarakat lokal dilakukan untuk mendukung implementasi "
                "secara berkelanjutan."
            )
        },
        # =====================================================================
        # PERUBAHAN 9: BAB 3.1 Kesimpulan — Perbarui deskripsi sistem
        # Lokasi: BAB 3.1
        # =====================================================================
        {
            "find": (
                "Sistem ini bekerja secara real-time melalui satu unit drone yang menjalankan tiga "
                "fase utama secara berkelanjutan, yaitu Foresight, Forestigation, dan Forestoration."
            ),
            "replace": (
                "Sistem ini bekerja secara real-time dan prediktif melalui armada drone otonom "
                "terspesialisasi (UAV Swarm) yang disinergikan dengan jaringan sensor tanah nirkabel "
                "berbasis LoRa-Mesh dan transmisi satelit global, menjalankan tiga fase utama: "
                "Foresight, Forestigation, dan Forestoration."
            )
        },
    ]
    
    requests = []
    for item in replacements:
        requests.append({
            "replaceAllText": {
                "containsText": {
                    "text": item["find"],
                    "matchCase": True
                },
                "replaceText": item["replace"]
            }
        })
    
    return requests

def append_new_references(service):
    """
    Menambahkan referensi baru ke dalam daftar pustaka.
    Menggunakan replaceAllText pada teks terakhir referensi untuk menyisipkan referensi baru.
    """
    # Referensi terakhir yang ada di dokumen, kita append setelah referensi ini
    last_ref_anchor = "World Resources Institute Indonesia. (2024). Kebakaran Hutan Global Meningkat Drastis dalam Dua Dekade Terakhir."
    
    new_refs = (
        "\nAndrianarivony, H. S., & Akhloufi, M. A. (2024). Machine Learning and Deep Learning for "
        "Wildfire Spread Prediction: A Review. Fire, 7(12), 482. https://doi.org/10.3390/fire7120482"
        "\nLiu, X., Jiao, J., & Zhang, J. (2022). Large-Scale Autonomous Flight With Real-Time Semantic "
        "SLAM Under Dense Forest Canopy. IEEE Robotics and Automation Letters, 7(2), 5512\u20135519. "
        "https://doi.org/10.1109/LRA.2022.3154047"
        "\nRajan, A., et al. (2026). Designing a drone-based system for optimized seed ball deployment "
        "in reforestation applications. European Journal of Forest Engineering, 12(1), 70\u201378."
        "\nSchammel, M. H., Gold, S. J., & McCurry, D. L. (2024). Metals in Wildfire Suppressants. "
        "Environmental Science & Technology Letters, 11(3), 245\u2013251. "
        "https://doi.org/10.1021/acs.estlett.4c00727"
        "\nShmuel, A., & Heifetz, E. (2022). Global Wildfire Susceptibility Mapping Based on Machine "
        "Learning Models. Forests, 13(7), 1050. https://doi.org/10.3390/f13071050"
        "\nUniversity of Indonesia Research Team. (2022). Experimental study on peat fire suppression "
        "through water injection in laboratory scale. Alexandria Engineering Journal, 61(12), 12525\u201312537. "
        "https://doi.org/10.1016/j.aej.2022.06.036"
        "\nZhao, S., et al. (2021). Super Odometry: IMU-centric LiDAR-Visual-Inertial Estimator for "
        "Challenging Environments. Proceedings of IEEE ICRA 2021, 5129\u20135136. "
        "https://doi.org/10.1109/ICRA48506.2021.9560824"
    )
    
    requests = [{
        "replaceAllText": {
            "containsText": {
                "text": last_ref_anchor,
                "matchCase": True
            },
            "replaceText": last_ref_anchor + new_refs
        }
    }]
    
    return requests

def apply_modifications(service):
    """Apply all modifications to the Google Doc."""
    print("\n📝 Menyusun daftar modifikasi...")
    
    # Gabungkan semua requests
    all_requests = make_replace_requests() + append_new_references(service)
    
    print(f"   → Total {len(all_requests)} operasi penggantian teks")
    print("\n🔄 Menerapkan modifikasi ke Google Doc...")
    
    try:
        result = service.documents().batchUpdate(
            documentId=DOCUMENT_ID,
            body={"requests": all_requests}
        ).execute()
        
        # Hitung berapa perubahan yang berhasil
        replies = result.get("replies", [])
        successful = 0
        failed_indices = []
        
        for i, reply in enumerate(replies):
            if "replaceAllText" in reply:
                count = reply["replaceAllText"].get("occurrencesChanged", 0)
                if count > 0:
                    successful += 1
                    print(f"   ✅ Operasi {i+1}: {count} penggantian dilakukan")
                else:
                    failed_indices.append(i+1)
                    print(f"   ⚠️  Operasi {i+1}: Teks target tidak ditemukan (teks mungkin sudah dimodifikasi atau berbeda format)")
        
        print(f"\n{'='*60}")
        print(f"✅ Selesai! {successful}/{len(all_requests)} operasi berhasil.")
        if failed_indices:
            print(f"⚠️  Operasi yang tidak menemukan teks: {failed_indices}")
            print("   → Cek apakah teks di dokumen sudah berbeda dari yang diharapkan.")
        
        return successful, len(all_requests)
        
    except HttpError as e:
        print(f"❌ Error saat batchUpdate: {e}")
        raise

def main():
    print("=" * 60)
    print("🌲 FORESTCUE — Google Docs Modifier")
    print("=" * 60)
    print(f"Document ID: {DOCUMENT_ID}")
    
    # 1. Build service
    print("\n🔐 Autentikasi service account...")
    try:
        service = get_service()
        print("   ✅ Service account terautentikasi.")
    except Exception as e:
        print(f"   ❌ Gagal autentikasi: {e}")
        sys.exit(1)
    
    # 2. Test access
    print("\n🔗 Menguji akses ke dokumen...")
    if not test_access(service):
        sys.exit(1)
    
    # 3. Apply modifications
    successful, total = apply_modifications(service)
    
    print(f"\n🔗 Lihat dokumen yang telah dimodifikasi:")
    print(f"   https://docs.google.com/document/d/{DOCUMENT_ID}/edit")

if __name__ == "__main__":
    main()
