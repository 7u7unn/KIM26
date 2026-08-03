# Diagram & Flowchart Forestcue (PKM-GFT 2026)

> Instruksi: Render kode Mermaid di bawah ini menggunakan Mermaid Live Editor (https://mermaid.live)
> atau plugin Mermaid di editor markdown.
> Untuk gambar yang perlu dibuat secara manual, tersedia deskripsi ilustrator.

---

## Gambar 2.1 — Arsitektur Sistem Forestcue: VIGIL, BLAZE & Ground Sensor Network

```mermaid
%%{init: {"flowchart": {"htmlLabels": true}, "themeCSS": ".block-title { background-color: #DBEAFE; color: #1E3A8A; font-weight: 700; padding: 2px 6px; border-radius: 4px; }"}}%%
flowchart LR
    VIGIL["<span class='block-title'>VIGIL</span><br/>Thermal/RGB + LiDAR/IMU<br/>Edge AI hotspot mapping"]
    IOT["<span class='block-title'>Ground IoT Sensor Network</span><br/>CO/CO2 + suhu/kelembaban gambut<br/>TEG/DSSC batteryless + LoRaWAN + gateway LoRa"]
    GCS["<span class='block-title'>GCS Ground Control System</span><br/>AI XGBoost + CNN-LSTM<br/>Dashboard real-time + C2"]
    BLAZE["<span class='block-title'>BLAZE</span><br/>SLAM navigation + quick-release payload<br/>Pemadaman: ball/sprayer; Seeder: seed ball"]
    SATGAS["<span class='block-title'>Tim Darat</span><br/>Water injection subsurface"]

    VIGIL -->|"data termal + koordinat hotspot"| GCS
    IOT -->|"alert anomali + backhaul satelit"| GCS
    GCS -->|"perintah misi"| BLAZE
    GCS -->|"koordinat peat fire"| SATGAS
    SATGAS -->|"konfirmasi pemadaman"| GCS

    classDef compactBlock fill:#F8FAFC,stroke:#2563EB,stroke-width:1.5px,color:#0F172A;
    class VIGIL,IOT,GCS,BLAZE,SATGAS compactBlock;
```

---

## Gambar 2.2 — Arsitektur Ground IoT Sensor Node (Self-Sustainable Power Supply)

```mermaid
flowchart LR
    subgraph HARVEST["Energy Harvesting"]
        TEG["Thermoelectric Generator TEG\"]
        DSSC["Sub-Canopy DSSC Solar Cell"]
    end

    subgraph PMIC["Power Management IC"]
        IC["Micro-Power PMIC\nTI BQ25570"]
        SC["Superkapasitor 5.5V / 1.5F\nlebih dari 500.000 siklus pengisian"]
    end

    subgraph SENSOR["Sensor Node"]
        CO["Sensor CO/CO2\ndeteksi smoldering gambut"]
        SOILTEMP["Sensor Suhu dan Kelembaban Tanah"]
        LORAWAN["SoC LoRaWAN"]
    end

    subgraph COMM["Komunikasi"]
        MESH["LoRa Mesh Network"]
        GW["LoRa Gateway"]
        GWLORA["Gateway LoRa\n(Homebase — koneksi lokal)"]
        GCS["Ground Control System GCS"]
    end

    TEG --> IC
    DSSC --> IC
    IC --> SC
    SC --> CO
    SC --> SOILTEMP
    SC --> LORAWAN
    CO --> LORAWAN
    SOILTEMP --> LORAWAN
    LORAWAN -->|"Telemetri setiap 15-30 menit"| MESH
    MESH --> GW
    GW --> GWLORA
    GWLORA --> GCS
```

---

## Gambar 2.3 — Alur Deteksi Dua-Lapis Fase Foresight: VIGIL + Ground Sensor Network

```mermaid
flowchart TD
    START(["Kondisi Hutan Normal — Patroli Rutin"])

    subgraph DETECT["Sistem Deteksi Paralel"]
        VIGIL_FLY["VIGIL Patroli Udara\n(Thermal + RGB + LiDAR)"]
        GROUND["Ground Sensor Mesh LoRaWAN\n(CO/CO2 + Kelembaban Gambut)"]
    end

    ANOM_THERM{"Anomali Termal Terdeteksi?"}
    ANOM_GAS{"Anomali CO/CO2 Terdeteksi?"}

    subgraph CLASSIFY["Klasifikasi Jenis Ancaman oleh AI"]
        SURFACE["Surface Fire\napi terbuka permukaan vegetasi"]
        PEAT["Peat Smoldering\ngambut terbakar bawah tanah 0.5-2 m"]
    end

    GCS["GCS Alert Otomatis\nKoordinat Presisi + Risk Score"]
    BLAZE_LAUNCH["BLAZE Diluncurkan\nModul sesuai jenis api"]
    SATGAS["Tim Darat Manggala Agni\nDiinformasikan untuk Peat Fire"]

    START --> VIGIL_FLY
    START --> GROUND
    VIGIL_FLY --> ANOM_THERM
    GROUND --> ANOM_GAS
    ANOM_THERM -->|"Ya"| SURFACE
    ANOM_GAS -->|"Ya"| PEAT
    ANOM_THERM -->|"Tidak — lanjut patroli"| VIGIL_FLY
    ANOM_GAS -->|"Tidak — monitor terus"| GROUND
    SURFACE --> GCS
    PEAT --> GCS
    GCS --> BLAZE_LAUNCH
    GCS -->|"Jika Peat Fire"| SATGAS
```

---

## Gambar 2.4 — [ILUSTRASI DIPERLUKAN] Foresight, Fase Pemantauan

**Deskripsi untuk ilustrator:**
Ilustrasi visual VIGIL terbang di atas kanopi hutan tropis dengan:
- Tampilan thermal camera overlay (heat signature merah-kuning pada titik panas)
- Node sensor tanah di bawah pohon dengan ikon sinyal LoRa
- Panah data dari VIGIL dan node sensor menuju ikon GCS/laptop di homebase
- Latar belakang hutan tropis lebat dengan asap tipis di kejauhan
- Gaya: ilustrasi teknis semi-realistis / infografis modern berwarna biru-hijau

---

## Gambar 2.5 — Mekanisme Detachable Mounting BLAZE

```mermaid
flowchart LR
    subgraph BLAZE["BLAZE — Drone Hexacopter Kustom"]
        FRAME["Frame Hexacopter\nBody Utama + Avionik"]
        MOUNT["Quick-Release\nDetachable Mounting System"]
    end

    subgraph MOD_A["Modul Pemadaman — Forestigation"]
        BALL["Fire-Extinguishing Ball\nDispenser Pneumatik MAP"]
        SPRAY["Water-Based Wetting Agent\nTangki + Sprayer"]
    end

    subgraph MOD_B["Modul Seeder — Forestoration"]
        SEED["Seed Ball Pneumatic Dispenser"]
        HOPPER["Biodegradable Seed Ball Hopper\n(benih + seed coating)"]
    end

    HOMEBASE["Homebase\nPergantian Modul Cepat"]

    FRAME --- MOUNT
    MOUNT <-->|"Tukar modul sesuai fase misi"| HOMEBASE
    HOMEBASE --> MOD_A
    HOMEBASE --> MOD_B
    MOD_A -->|"Pasang untuk Forestigation"| MOUNT
    MOD_B -->|"Pasang untuk Forestoration"| MOUNT
```

---

## Gambar 2.6 — Alur Kerja Fase Forestoration

```mermaid
flowchart TD
    SAFE(["Area Dinyatakan Aman oleh VIGIL"])

    BLAZE_RETURN["BLAZE Kembali ke Homebase"]
    SWAP["Tukar Modul: Pemadaman ke Seeder\n(Quick-Release Detachable Mount)"]

    SCAN["VIGIL Pemindaian Multispektral Lahan\nNDVI + SAVI + Red-Edge Index"]

    AI_SOIL["AI Analisis Kondisi Tanah\nRandom Forest Regression\nPrediksi N P K Kelembaban\n(R-squared lebih dari 0.80)"]

    AI_SPEC["AI Rekomendasi Spesies Pionir Tropis\nShorea spp. Dipterocarpaceae\natau Fabaceae pioneer untuk gambut\nsesuai kondisi tanah spesifik"]

    subgraph SEED_DEPLOY["BLAZE Seed Deployment"]
        TIMING["Timing Optimal:\n2-4 minggu setelah hujan pertama pascakebakaran"]
        SEEDBALL["Penyebaran Seed Ball Biodegradable\nSeed Coating: kompos + lempung + nutrisi + antijamur"]
        GERM["Target Germination Rate: 30-60 persen\n(Rajan et al. 2026 — uji lapangan tropis)"]
    end

    MONITOR["VIGIL Monitoring NDVI Berkala\nEvaluasi keberhasilan revegetasi\nAkumulasi biomassa 2x vs manual planting\n(Shteto et al. 2025)"]

    REPORT(["Laporan Koordinat Tanam + Status ke GCS"])

    SAFE --> BLAZE_RETURN
    BLAZE_RETURN --> SWAP
    SWAP --> SCAN
    SCAN --> AI_SOIL
    AI_SOIL --> AI_SPEC
    AI_SPEC --> TIMING
    TIMING --> SEEDBALL
    SEEDBALL --> GERM
    GERM --> MONITOR
    MONITOR -->|"Zona pertumbuhan kurang\nperlukan penyebaran ulang"| SCAN
    MONITOR --> REPORT
```

---

## Gambar 2.7 — [ILUSTRASI DIPERLUKAN] Forestoration, Fase Pemulihan

**Deskripsi untuk ilustrator:**
Ilustrasi visual BLAZE dalam konfigurasi Seeder terbang rendah di atas lahan bekas terbakar:
- Seed ball jatuh dari dispenser dengan lintasan parabola ke tanah hitam bekas kebakaran
- VIGIL terbang lebih tinggi melakukan monitoring dengan overlay NDVI (gradasi warna hijau-merah)
- Tanah hitam bekas kebakaran dengan titik-titik hijau kecil (benih mulai berkecambah)
- Homebase di kejauhan terlihat rak modul (Modul Pemadaman dan Modul Seeder)
- Gaya: ilustrasi teknis semi-realistis / infografis modern berwarna hijau-coklat

---

## Gambar 2.8 — Timeline Penerapan Forestcue

```mermaid
gantt
    title Timeline Implementasi Forestcue 4 Tahun
    dateFormat  YYYY-MM
    axisFormat  %Y

    section Tahap 1 Riset dan Desain 2026
    Kajian literatur dan analisis gap          :done, t1a, 2026-01, 3M
    Desain konseptual VIGIL dan BLAZE          :done, t1b, 2026-03, 3M
    Desain Ground Sensor Node TEG LoRa         :done, t1c, 2026-04, 4M
    Perancangan algoritma AI XGBoost CNN-LSTM  :t1d, 2026-06, 4M

    section Tahap 2 Pengembangan dan Prototipe 2026-2027
    Fabrikasi prototipe VIGIL                  :t2a, 2026-10, 6M
    Fabrikasi prototipe BLAZE dan Modul        :t2b, 2026-10, 8M
    Uji unit sensor IoT dan TEG di laboratorium :t2c, 2027-01, 4M
    Integrasi sistem dan uji bench             :t2d, 2027-04, 4M

    section Tahap 3 Uji Lapangan dan Regulasi 2027-2028
    Pengurusan izin BVLOS Kemenhub             :t3a, 2027-07, 6M
    Uji lapangan terbatas Riau atau Kalteng    :t3b, 2027-09, 6M
    Kalibrasi model AI dengan data lokal       :t3c, 2027-10, 5M
    Evaluasi dan optimalisasi sistem           :t3d, 2028-01, 4M

    section Tahap 4 Ekspansi 2028
    Penerapan skala penuh zona prioritas       :t4a, 2028-04, 6M
    Integrasi dengan SiPongi KLHK             :t4b, 2028-06, 4M
    Program edukasi Satgas Karhutla            :t4c, 2028-07, 5M
    Monitoring dan keberlanjutan sistem        :t4d, 2028-10, 6M
```

---

## Ringkasan Status Diagram

| Kode | Deskripsi | Tipe | Status |
|---|---|---|---|
| Gambar 2.1 | Arsitektur Sistem Keseluruhan | Mermaid Flowchart | Siap render |
| Gambar 2.2 | Ground IoT Node Self-Sustainable | Mermaid Flowchart | Siap render |
| Gambar 2.3 | Alur Deteksi Dua-Lapis Foresight | Mermaid Flowchart | Siap render |
| Gambar 2.4 | Ilustrasi Foresight | Perlu dibuat ilustrator | Deskripsi tersedia |
| Gambar 2.5 | Detachable Mounting BLAZE | Mermaid Flowchart | Siap render |
| Gambar 2.6 | Alur Kerja Forestoration | Mermaid Flowchart | Siap render |
| Gambar 2.7 | Ilustrasi Forestoration | Perlu dibuat ilustrator | Deskripsi tersedia |
| Gambar 2.8 | Timeline Gantt 4 Tahun | Mermaid Gantt | Siap render |

---

## Gambar 2.9 — Arsitektur AI Forestcue: Pipeline 4 Subsistem

```mermaid
flowchart TD
    subgraph INPUT["Sumber Data Input"]
        D1["NASA FIRMS MODIS/VIIRS\n(hotspot historis)"]
        D2["Sentinel-2 Multitemporal\n(citra satelit 10 m)"]
        D3["BMKG\n(cuaca, angin, hujan)"]
        D4["BRGM SIPALAGA\n(groundwater level gambut)"]
        D5["VIGIL Thermal + RGB\n(citra drone real-time)"]
        D6["Ground Sensor CO/CO2\n(LoRaWAN mesh)"]
        D7["UAV Multispektral\n(NDVI, SAVI, Red-Edge)"]
    end

    subgraph AI1["Subsistem 1 — Peta Risiko Kebakaran"]
        M1["XGBoost + Random Forest\nEnsemble\n(AUC lebih dari 0.85\nakurasi ~94.8% untuk gambut Indonesia)"]
        O1["Output: Peta Kerawanan\n(update setiap 6 jam)\nthreshold alert lebih dari 0.75"]
    end

    subgraph AI2["Subsistem 2 — Deteksi Titik Api dan Navigasi"]
        M2["YOLOv8\n(onboard Edge Computing\nVIGIL dan BLAZE)\nPresisi lebih dari 90 persen\nlatensi kurang dari 50 ms"]
        O2["Output: Bounding Box\nkoordinat titik api\n+ obstacle detection\n+ confidence score"]
    end

    subgraph AI3["Subsistem 3 — Prediksi Penyebaran Api"]
        M3["Cellular Automata\n+ ConvLSTM Hybrid\n(prediksi t+1, t+3, t+6 jam)"]
        O3["Output: Probabilistic\nFire Spread Map\n(untuk routing BLAZE)"]
    end

    subgraph AI4["Subsistem 4 — Rekomendasi Benih"]
        M4a["Random Forest Regression\n(estimasi N, P, K,\nkelembaban — R-squared lebih dari 0.80)"]
        M4b["Random Forest Classifier\n+ MCDM AHP-TOPSIS\n(ranking spesies pionir lokal)"]
        O4["Output: Peta Rekomendasi\nSpesies per Plot\n(resolusi 10 m/piksel)"]
    end

    subgraph OUTPUT["Aksi Sistem"]
        GCS["GCS Dashboard\n+ Alert Otomatis"]
        VIGIL_ACT["VIGIL\npatroli terjadwal"]
        BLAZE_ACT["BLAZE\npemadaman"]
        BLAZE_SEED["BLAZE Modul Seeder\ndeploy benih spesifik"]
    end

    D1 --> M1
    D2 --> M1
    D3 --> M1
    D4 --> M1
    D5 --> M2
    D6 --> GCS
    D2 --> M3
    D3 --> M3
    D4 --> M3
    D7 --> M4a

    M1 --> O1
    M2 --> O2
    M3 --> O3
    M4a --> M4b
    M4b --> O4

    O1 --> GCS
    O2 --> GCS
    O3 --> GCS
    O4 --> GCS

    GCS --> VIGIL_ACT
    GCS --> BLAZE_ACT
    GCS --> BLAZE_SEED
```

---

## Tabel Referensi per Algoritma AI

| Algoritma | Referensi Utama | Dataset Utama |
|---|---|---|
| **XGBoost + RF** (risk prediction) | Shmuel & Heifetz (2022) *Forests* MDPI | NASA FIRMS, BMKG, BRGM, Sentinel-2, SRTM |
| **YOLOv8** (fire detection + nav) | *Improved Wildfire Smoke Detection YOLOv8 UAV* (MDPI Drones 2023); Ramadan et al. (2024) *Drones* MDPI | D-Fire dataset, FLAME2 IEEE, citra uji lapangan |
| **CA + ConvLSTM** (fire spread) | Andrianarivony & Akhloufi (2024) *Fire* MDPI; Khalaf et al. (2024) | Sentinel-2 multitemporal, BMKG per-jam, peta gambut BRGM |
| **RF Classifier + MCDM AHP-TOPSIS** (benih) | Rajan et al. (2026) *Euro J Forest Eng*; Remote Sensing MDPI (2023-2025) | UAV multispektral + ground truth in-situ, Flora Malesiana/BRIN |
