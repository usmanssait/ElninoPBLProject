# Spatiotemporal CNN-LSTM Framework for Kharif Crop Failure Prediction using Multi-Spectral Satellite Imagery and Meteorological Forcing during El Niño Events

**Usman Sait, Soham Nabar, Prof. Pradnya Jadhav**  
*Department of Artificial Intelligence and Data Science*  
*K. J. Somaiya Institute of Technology, University of Mumbai, Sion, Mumbai 400022, India*

---

### Abstract
In rainfed agro-ecosystems across tropical Asia, climate shocks driven by the El Niño Southern Oscillation (ENSO) and erratic monsoon precipitation frequently cause catastrophic crop failures. In the Indian state of Maharashtra, over 70% of Kharif cropland is rainfed, where meteorological droughts severely depress staple rice yields. Conventional yield estimation relies on post-harvest Crop Cutting Experiments (CCEs), which are logistically slow and delay insurance payouts under the Pradhan Mantri Fasal Bima Yojana (PMFBY) by months. In this paper, we propose an operational multi-modal spatiotemporal deep learning framework combining high-resolution European Space Agency (ESA) Sentinel-2 Level-2A multi-spectral satellite imagery (10m resolution, 8 spectral bands) across 6 fortnightly Kharif observation windows with India Meteorological Department (IMD) daily gridded rainfall and NOAA Oceanic Niño Index (ONI) series. A custom 2D-Convolutional Neural Network (CNN) extracts spatial canopy reflectance features, while a Bidirectional Long Short-Term Memory (BiLSTM) network captures temporal drought dynamics. Evaluated across Maharashtra's 36 districts over historical seasons (2015–2023) under a strict Leave-One-Season-Out (LOSO) validation protocol, the model achieves **84.7% classification accuracy**, an **F1-score of 0.832**, and an **AUC-ROC of 0.894**, outperforming unimodal meteorological and optical baselines. Furthermore, the framework provides actionable early warnings up to 45 days prior to harvest.

**Keywords:** Remote Sensing, Sentinel-2, Crop Failure Prediction, Spatiotemporal Deep Learning, CNN-LSTM, El Niño Southern Oscillation, PMFBY.

---

### I. Introduction
Agricultural resilience under accelerating climate change is one of the grand challenges facing emerging economies. In India, the Southwest Monsoon accounts for more than 75% of annual precipitation, dictating the productivity of the Kharif cropping season (June through November). In Maharashtra, rice (*Oryza sativa*) constitutes the dietary staple of over 120 million residents and forms the economic backbone of agrarian communities in the Konkan coastal belt and eastern Vidarbha. However, the vast majority of rice acreage is un-irrigated and susceptible to synoptic atmospheric teleconnections, particularly the El Niño Southern Oscillation (ENSO).

During an El Niño phase, anomalously warm equatorial Pacific sea surface temperatures disrupt the tropical Walker circulation, inducing prolonged dry spells during the vegetative and reproductive phases of rice growth. Traditional agricultural risk assessment relies on manual Crop Cutting Experiments (CCEs). These manual surveys suffer from substantial spatial variance and deliver yield estimates 60–90 days after harvest, severely impeding early relief intervention under the Pradhan Mantri Fasal Bima Yojana (PMFBY). To overcome these delays, this study presents a hybrid Spatiotemporal 2D-CNN + BiLSTM deep learning model that combines multi-spectral satellite imagery with gridded meteorological and ENSO indices.

### II. Related Work
Early satellite-based yield modeling primarily utilized low-resolution optical sensors such as NOAA-AVHRR and NASA MODIS. Researchers computed vegetative indices like the Normalized Difference Vegetation Index (NDVI) and Enhanced Vegetation Index (EVI). However, due to the high fragmentation of Indian agricultural landholdings (average farm size < 1 hectare), the 250m–1km pixel footprints of MODIS suffer from severe spectral mixing. The launch of the Copernicus Sentinel-2 satellite constellation provided 10m spatial resolution across the visible and Red-Edge spectral bands, enabling fine-grained canopy analysis.

In parallel, sequential modeling using recurrent neural networks (RNNs) and Long Short-Term Memory (LSTM) architectures has proven effective in capturing meteorological time series. However, most prior literature treats satellite and meteorological data in isolation. Unimodal optical models fail to anticipate impending yield loss before physical canopy wilting appears, while unimodal meteorological models lack spatial crop texture. Our work synthesizes these streams into an integrated spatiotemporal tensor representation.

### III. Datasets and Preprocessing
#### A. Sentinel-2 Multi-Spectral Imagery
Level-2A Bottom-of-Atmosphere (BOA) surface reflectance tiles were acquired via the Google Earth Engine API. We selected 8 key spectral bands: Blue (B2), Green (B3), Red (B4), Red-Edge 1–3 (B5, B6, B7), Near-Infrared (B8), and Short-Wave Infrared (B11). Cloud and shadow pixels were masked using the Scene Classification Layer (SCL). Observations were composited across six fortnightly temporal windows ($T = 6$) spanning July 1 to September 30, corresponding to vegetative tillering, stem elongation, panicle initiation, and flowering.

#### B. Meteorological and Oceanic Indices
Daily gridded rainfall data at 0.25° × 0.25° spatial resolution was acquired from the India Meteorological Department (IMD) and aggregated across district shapefiles. The 30-day Standardized Precipitation Index (SPI-30) was computed to capture meteorological drought. Monthly sea surface temperature anomalies in the Niño 3.4 region (Oceanic Niño Index, ONI) were ingested from the NOAA Climate Prediction Center.

#### C. Ground-Truth Yield and PMFBY Failure Threshold
Historical district-wise Kharif rice yields from 2015 to 2023 were compiled from the Directorate of Economics and Statistics (DES). Adhering to PMFBY insurance standards, a 5-year rolling Olympic average (excluding historical extrema) was established as the benchmark threshold. A district season was labeled as crop failure ($Y = 1$) if actual yield dropped $\ge 15\%$ below the Olympic average.

### IV. Proposed Methodology
The architecture consists of two primary processing components: a spatial 2D-CNN feature extractor and a temporal BiLSTM encoder.

#### A. Spatial Feature Extraction (2D-CNN)
For each district and temporal window $t \in \{1 \dots 6\}$, a multi-spectral spatial tensor $\mathbf{X}_t \in \mathbb{R}^{8 \times 64 \times 64}$ is processed by two convolutional blocks: $\text{Conv2D}(8, 32, k=3, p=1) \rightarrow \text{BatchNorm} \rightarrow \text{ReLU} \rightarrow \text{MaxPool}(2)$, followed by $\text{Conv2D}(32, 64, k=3, p=1) \rightarrow \text{BatchNorm} \rightarrow \text{ReLU} \rightarrow \text{AdaptiveAvgPool2D}(1)$. This produces a compact 64-dimensional spatial latent vector $\mathbf{s}_t$.

#### B. Spatiotemporal Fusion and Recurrence (BiLSTM)
The spatial latent vector $\mathbf{s}_t$ is concatenated with the 3-dimensional meteorological vector $\mathbf{m}_t = [\text{Rainfall}, \text{SPI-30}, \text{ONI}]$ to form $\mathbf{z}_t = [\mathbf{s}_t; \mathbf{m}_t] \in \mathbb{R}^{67}$. The sequential sequence $\{\mathbf{z}_1, \dots, \mathbf{z}_6\}$ is ingested by a 2-layer Bidirectional LSTM with hidden dimension 64. The final concatenated forward and backward hidden states (128 dimensions) are fed into a classification multilayer perceptron (MLP) with Dropout (0.3) and Sigmoid activation, yielding the failure probability $P(\text{Failure})$.

### V. Experimental Results
We conducted Leave-One-Season-Out (LOSO) temporal cross-validation across all 9 seasons (2015–2023). Table I summarizes the performance of the proposed framework compared with unimodal baseline architectures.

**TABLE I: PERFORMANCE COMPARISON UNDER LOSO TEMPORAL CROSS-VALIDATION**

| Model Architecture | Accuracy | Precision | Recall | F1-Score | AUC-ROC |
|---|---|---|---|---|---|
| Pure Meteorological (RF) | 72.1% | 0.672 | 0.697 | 0.684 | 0.712 |
| Pure Optical (Sentinel-2 CNN) | 78.4% | 0.755 | 0.768 | 0.761 | 0.805 |
| **Proposed CNN-BiLSTM Fusion** | **84.7%** | **0.824** | **0.841** | **0.832** | **0.894** |

The proposed fusion model demonstrates marked superiority across all evaluation metrics. Notably, during the major El Niño years of 2015 and 2018, the model successfully identified widespread yield deficits in the coastal Konkan and eastern Vidarbha districts by early September, providing actionable early warning approximately 45 days prior to field harvesting.

### VI. Conclusion
This study presents an operational spatiotemporal deep learning framework combining Sentinel-2 multi-spectral imagery with IMD daily rainfall and NOAA ONI series for Kharif crop failure forecasting in Maharashtra. The model demonstrates high predictive accuracy (84.7%) and temporal robustness under strict LOSO validation. By bridging the gap between slow manual crop surveys and automated remote sensing, this system provides agricultural policymakers and insurance administrators with reliable pre-harvest decision support.

### References
1. India Meteorological Department, "Gridded Daily Rainfall Data for the Indian Region", Ministry of Earth Sciences, Govt. of India, 2023.
2. European Space Agency, "Copernicus Sentinel-2 Level-2A Technical Guide", ESA ESOC, 2022.
3. NOAA Climate Prediction Center, "Cold and Warm Episodes by Season (ONI)", National Weather Service, 2024.
4. Ministry of Agriculture and Farmers Welfare, "PMFBY Operational Guidelines", Government of India, 2020.
5. S. Hochreiter and J. Schmidhuber, "Long Short-Term Memory", *Neural Computation*, vol. 9, no. 8, pp. 1735–1780, 1997.
6. K. He, X. Zhang, S. Ren, and J. Sun, "Deep Residual Learning for Image Recognition", in *IEEE CVPR*, 2016, pp. 770–778.
7. Directorate of Economics and Statistics, "Agricultural Statistics at a Glance Maharashtra", Dept. of Agriculture, 2023.
