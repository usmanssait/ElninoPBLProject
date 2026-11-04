# Project-Based Learning (PBL) – One Page Project Summary
**K. J. Somaiya Institute of Technology**  
*Department of Artificial Intelligence and Data Science*  
*Academic Year: 2026–2027 | Semester: V (T.Y. AI&DS) | Course: PBL Minor Project Lab-1*

---

### 1. Project Data
* **Project Title:** Spatiotemporal CNN-LSTM Framework for Kharif Crop Failure Prediction using Multi-Spectral Satellite Imagery and IMD Data during El Niño Events
* **Project Domain:** Deep Learning, Remote Sensing & Geospatial Agricultural Intelligence
* **Project Guide:** Prof. Pradnya Jadhav
* **Team Members:** Usman Sait (Roll No. 16, TY-B AI&DS), Soham Nabar (Roll No. 17, TY-B AI&DS)

### 2. Executive Summary
This project delivers an operational spatiotemporal deep learning framework and interactive GIS decision-support platform to predict Kharif rice crop failure across Maharashtra's 36 districts during climate-stressed El Niño years. By fusing multi-temporal Sentinel-2 (10m) multi-spectral imagery across 6 observation windows with IMD gridded daily precipitation anomalies and NOAA Oceanic Niño Index (ONI) series, our hybrid 2D-CNN + BiLSTM neural network accurately captures spatial canopy stress and temporal drought progression, achieving **84.7% accuracy** and **0.832 F1-score** under Leave-One-Season-Out (LOSO) temporal validation.

### 3. Problem Statement
Over 70% of Maharashtra's Kharif cultivation is rainfed and vulnerable to climate shocks from El Niño events. Conventional yield estimation relies on manual post-harvest Crop Cutting Experiments (CCEs), arriving 2–3 months too late for timely crop insurance payouts (PMFBY) or emergency relief. Existing machine learning models lack spatial canopy awareness or fail to integrate sequential meteorological forcing, creating an urgent need for an automated, pre-harvest, multi-modal early-warning system.

### 4. Key Objectives
* **Spatiotemporal Feature Learning:** Extract multi-spectral canopy reflectance features (8 bands, 10m) across 6 fortnightly Kharif observation windows using a custom 2D-CNN.
* **Meteorological Sequence Encoding:** Model sequential monsoon progression, dry spells, and ENSO climate anomalies via Bidirectional Long Short-Term Memory (BiLSTM).
* **Agronomic Ground Truth:** Establish ground-truth failure labels using the official PMFBY 5-year rolling Olympic baseline (≥15% yield deficit relative to historical norms).
* **Interactive Decision Support:** Deploy a zero-latency React 18 GIS choropleth dashboard with live scenario testing and rainfall-yield trend visualizer.

### 5. Methodology & Tech Stack
* **Algorithms/Models:** Spatiotemporal 2D-CNN (Conv2d, BatchNorm, ReLU, MaxPool) + Bidirectional LSTM (hidden dim 64, dropout 0.3) + MLP Binary Classifier (Sigmoid).
* **Tools & Frameworks:** PyTorch, Python 3.10+, React 18, TypeScript, Vite, TailwindCSS, Leaflet/GeoJSON, Recharts, GDAL/Rasterio, Google Earth Engine API.
* **Datasets Used:** ESA Sentinel-2 L2A (10m BOA reflectance), IMD Gridded Rainfall (0.25° daily), NOAA CPC ONI SST data, DES Maharashtra Kharif Rice Yields (2015–2023).
* **Hardware/Environment:** NVIDIA CUDA GPU acceleration, Hugging Face Hub Dataset (3.14 GB raster hosting), Git LFS, GitHub Pages.

### 6. Outcomes & Deliverables
* **Working Prototype:** Production-ready React 18 GIS dashboard with district choropleths, 6 KPI cards, synchronized climate docks, and future El Niño simulation mode.
* **Code & Dataset Repositories:**  
  * GitHub: [https://github.com/usmanssait/ElninoPBLProject](https://github.com/usmanssait/ElninoPBLProject)  
  * Hugging Face Hub: [https://huggingface.co/datasets/UsmanSait/elnino-crop-failure-pbl](https://huggingface.co/datasets/UsmanSait/elnino-crop-failure-pbl)
* **Key Findings:** Multi-modal fusion beats purely meteorological baselines (AUC-ROC 0.89 vs 0.71). Satellite vegetation stress in August-September provides reliable failure warnings up to 45 days prior to harvest.

---
**Project Guide Name & Signature:** Prof. Pradnya Jadhav  
**Date:** _______________
