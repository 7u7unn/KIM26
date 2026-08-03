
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