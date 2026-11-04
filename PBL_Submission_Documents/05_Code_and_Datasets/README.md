# PBL Project Codebase and Datasets Inventory
**K. J. Somaiya Institute of Technology**  
*Department of Artificial Intelligence and Data Science*  
*Project Title: Spatiotemporal CNN-LSTM Framework for Kharif Crop Failure Prediction using Multi-Spectral Satellite Imagery and IMD Data during El Niño Events*

---

## 1. Remote Repositories & Data Hub Links

* **GitHub Source Code Repository:**  
  👉 **[https://github.com/usmanssait/ElninoPBLProject](https://github.com/usmanssait/ElninoPBLProject)**  
  *(Contains full source code, React dashboard, Vite configuration, and PyTorch training scripts)*

* **Live Interactive Dashboard Deployment:**  
  👉 **[https://usmanssait.github.io/ElninoPBLProject/](https://usmanssait.github.io/ElninoPBLProject/)**

* **Hugging Face Hub Large Datasets & Model Weights:**  
  👉 **[https://huggingface.co/datasets/UsmanSait/elnino-crop-failure-pbl](https://huggingface.co/datasets/UsmanSait/elnino-crop-failure-pbl)**  
  *(Hosts the 3.14 GB classification raster `classified-10m-India-2020-Winter_rice-WGS84.tif`, Sentinel-2 multi-spectral arrays, and PyTorch `.pt` checkpoints)*

---

## 2. Codebase Directory Structure

```text
ElninoPBLProject/
├── .github/workflows/          # Automated GitHub Actions deployment pipeline
├── art/                        # Satellite terrain assets & dashboard verification captures
├── CNN_LSTM_Training/          # PyTorch Deep Learning Training Engine
│   ├── model.py                # Spatiotemporal 2D-CNN + BiLSTM neural architecture
│   ├── train.py                # Model training loop with Weighted Binary Cross-Entropy
│   ├── dataset.py              # PyTorch Dataset loader for multi-spectral tensors
│   └── evaluate_loso.py        # Leave-One-Season-Out temporal cross-validation
├── data/                       # Preprocessed tabular datasets & shapefiles
│   ├── maharashtra_districts.geojson  # GeoJSON boundaries for 36 districts
│   ├── imd_kharif_rainfall_2015_2023.csv # Gridded daily rainfall aggregated by district
│   ├── des_rice_yield_2015_2023.csv      # Ground-truth yields & Olympic baseline
│   └── noaa_oni_sst_indices.csv          # Oceanic Niño Index monthly anomalies
├── docs/                       # Technical architecture guides & diagrams
├── public/                     # Static icons, vector maps, and web manifest
├── src/                        # Interactive React 18 Frontend
│   ├── components/             # Reusable UI widgets, Choropleth map, charts, KPI cards
│   ├── context/                # Unified global state (Selected Year, District, Risk)
│   ├── pages/                  # Page views: Overview, Risk Map, Trends, Model Architecture
│   └── App.tsx                 # Root component with sidebar routing
├── scripts/                    # Automation scripts for doc generation & chat sync
├── hf_sync.py                  # CLI utility for Hugging Face Hub synchronization
├── package.json                # Node.js dependencies (React, Vite, Lucide, Recharts)
└── README.md                   # Complete repository documentation
```

---

## 3. How to Run Locally

### Frontend Dashboard
```bash
# 1. Install Node.js dependencies
npm install

# 2. Run local development server
npm run dev

# 3. Open browser
http://localhost:3000
```

### PyTorch CNN-LSTM Model
```bash
# 1. Activate Python virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# 2. Install PyTorch & GIS packages
pip install torch torchvision rasterio geopandas shapely numpy pandas scikit-learn

# 3. Download large raster files from Hugging Face
python hf_sync.py --repo-id UsmanSait/elnino-crop-failure-pbl --repo-type dataset

# 4. Run Leave-One-Season-Out Evaluation
python CNN_LSTM_Training/evaluate_loso.py
```
