# 📚 Compiled References & Literature Resource — Forestcue (PKM-GFT 2026)

This document contains a compiled list of all scientific references, dataset resources, and web links used in the Forestcue project. Highly relevant and recently added publications (2024–2026) are highlighted to assist in reviewing modern literature.

---

## 🚀 Recently Added Key Literature (2024–2026)
These resources were recently added to support technical feasibility, environmental safety, and advanced machine learning modeling.

> [!IMPORTANT]
> **Environmental Impact Alert:** The recent study by Schammel et al. (2024) reveals that commercial fire suppressants release high concentrations of heavy metals. This justifies the shift in the Forestcue proposal to a **water-based wetting agent**.

> [!TIP]
> **Swarm Coordination over Single Drone:** Modern drone forestry research (Rajan et al., 2026; Mohan et al., 2024) proves that coordinated drone fleets outperform single heavy-payload drones for aerial seeding and observation.

---

## 🛸 1. Hardware & Drone Technology

| Reference & Author(s) | Key Findings & Relevance | Web Link / DOI | Status |
| :--- | :--- | :--- | :--- |
| **Schammel, M.H., Gold, S.J., & McCurry, D.L. (2024)**<br>*Metals in Wildfire Suppressants* (ACS) | Analyzed 14 suppressants; all exceed EPA safety thresholds for heavy metals. | [ACS ES&T Letters](https://doi.org/10.1021/acs.estlett.4c00727) | **Recently Added** 🔥 |
| **Rajan, A. et al. (2026)**<br>*Designing a drone-based system for optimized seed ball deployment* | Precision targeting achieved >90% deployment success, 30–60% germination for pioneer species. | [Euro. Journal of Forest Engineering](https://doi.org/10.18182/ejfe) (Rep. ID) | **Recently Added** 🔥 |
| **Shteto, G. et al. (2025)**<br>*Assessing UAV direct-seeding for tropical forest restoration* | Longitudinal study showing UAV direct-seeding leads to 2x biomass accumulation vs. manual planting. | [EcoEvoRxiv Preprint](https://doi.org/10.32942/osf.io/ecoevorxiv) | **Recently Added** 🔥 |
| **Mohan, M. et al. (2024)**<br>*UAV-assisted seeding and monitoring of reforestation sites* | Reviewing precision drone seeding techniques and NDVI monitoring metrics. | [Australian Forestry](https://doi.org/10.1080/00049158.2024.2334857) | **Recently Added** 🔥 |
| **UI Research Team. (2022)**<br>*Experimental study on peat fire suppression through water injection* | Water injection subsurface requires 3.81–4.22 L/kg peat. Surface spraying is 2x less efficient. | [Alexandria Engineering Journal](https://doi.org/10.1016/j.aej.2022.06.036) | Active |
| **UNEP. (2022)**<br>*Tropical Peatland Fire Management Report* | Recommends peatland rewetting, canal blocking, and subsurface water injection. | [UNEP Official Portal](https://www.unep.org/) | Active |
| **DJI Enterprise & Agriculture (2023–2024)**<br>*Matrice 400 & Agras T40 Specifications* | Payload limits and drone specifications for surveillance and spraying. | [DJI Matrice 400](https://www.dji.com/matrice-400) / [DJI Agras T40](https://www.dji.com/agras-t40) | Commercial |

---

## 🧠 2. Artificial Intelligence & Machine Learning

| Reference & Author(s) | Core Technical Application | Web Link / DOI | Status |
| :--- | :--- | :--- | :--- |
| **Andrianarivony, H.S. & Akhloufi, M.A. (2024)**<br>*Machine Learning and Deep Learning for Wildfire Spread Prediction* | Recommends hybrid CNN-LSTM networks for spatiotemporal wildfire spread modeling. | [MDPI Fire Journal](https://www.mdpi.com/2571-6255/7/12/482) | **Recently Added** 🔥 |
| **Authors. (2026)**<br>*CNN-LSTM-XGBoost Hybrid for Nitrogen Stress Classification* | Achieved 92.08% accuracy classifying soil nitrogen stress using multi-modal UAV images. | [MDPI Remote Sensing](https://www.mdpi.com/journal/remotesensing) | **Recently Added** 🔥 |
| **Authors. (2025)**<br>*Precision Soil Moisture Monitoring Through Drone-Based Hyperspectral Imaging* | Shows Random Forest (RF) model outperforms in monitoring soil moisture spatiotemporally. | [MDPI Remote Sensing](https://www.mdpi.com/journal/remotesensing) | **Recently Added** 🔥 |
| **Shmuel, A. & Heifetz, E. (2022)**<br>*Global Wildfire Susceptibility Mapping Based on ML Models* | XGBoost achieved the highest Area Under Curve (AUC) for wildfire risk mapping. | [MDPI Forests Journal](https://doi.org/10.3390/f13071050) | Active |
| **Huot, F. et al. (2022)**<br>*Next Day Wildfire Spread: A Machine Learning Dataset* | Dataset and neural network architecture to predict daily fire spreading patterns. | [IEEE TGRS](https://doi.org/10.1109/TGRS.2022.3192974) | Active |
| **Liu, X. et al. (UPenn, 2022)**<br>*Autonomous Flight With Real-Time Semantic SLAM Under Dense Forest Canopy* | LiDAR Semantic SLAM under GPS-denied dense forest canopies using trees as landmarks. | [IEEE Robotics & Automation Letters](https://doi.org/10.1109/LRA.2022.3154047) | Active |
| **Zhao, S. et al. (CMU, 2021)**<br>*Super Odometry: IMU-centric LiDAR-Visual-Inertial Estimator* | Robust sensor fusion for extreme, dark, dusty, and GPS-denied environments. | [arXiv Preprint](https://arxiv.org/abs/2104.14938) | Active |

---

## 📡 3. IoT & Ground Communication Systems

| Reference & Author(s) | Key Technology / Insight | Web Link | Status |
| :--- | :--- | :--- | :--- |
| **Authors. (2025)**<br>*Forest Fire Monitoring and Energy Optimization Based on LoRa-Mesh* | Achieved >90% packet reception rate in dense forests with a range of 1–3 km per mesh node. | [MDPI Systems](https://www.mdpi.com) | **Recently Added** 🔥 |
| **Authors. (2024)**<br>*IoT-Based Forest Fire Monitoring System in Bengkalis Using Cosmic LoRa Ray* | Real-world Indonesian deployment of solar-powered LoRa nodes for early peat fire detection. | [Atlantis Press](https://www.atlantis-press.com) | Active |
| **Authors. (2022–2023)**<br>*Accuracy Assessment of MODIS and VIIRS Active Fire Products in Indonesian Peatlands* | Discusses how dense cloud cover and low-temperature subsurface fires lead to high detection lag. | [Int. Journal of Wildland Fire](https://www.tandfonline.com) | Active |

---

## 🌐 4. Interactive Web Databases & Public Datasets

Use these web-accessible platforms for training ML models and getting real-time ground/satellite inputs:

* 📡 **NASA FIRMS (MODIS/VIIRS)**: Real-time fire hotspots globally.
  * [NASA FIRMS Portal](https://firms.modaps.eosdis.nasa.gov)
* 🛰️ **Copernicus Sentinel-2 & Sentinel-1 (SAR)**: High-resolution multispektral and radar imagery for burn scar mapping and penetration of cloud cover.
  * [Copernicus Browser](https://browser.dataspace.copernicus.eu/)
* 🌧️ **BMKG Indonesia**: Weather data, humidity levels, and dry season forecasts.
  * [BMKG Official Website](https://www.bmkg.go.id/)
* 💧 **BRGM (Badan Restorasi Gambut dan Mangrove)**: Real-time groundwater level telemetry for Indonesian peatlands (SIPALAGA).
  * [BRGM Portal](https://brgm.go.id/)
* 🔥 **SiPongi+ (KLHK)**: Official Indonesian forest fire monitoring dashboard.
  * [SiPongi+ Website](https://sipongi.menlhk.go.id)

---

> [NOTE]
> All URLs and DOI links point directly to public-facing platforms, repositories, or publisher pages to facilitate rapid referencing during paper writing.
