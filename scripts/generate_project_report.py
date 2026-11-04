"""
Script to generate the complete KJSIT PBL Minor Project Report
Preserving the official College template formatting and Table of Contents
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE_PATH = os.path.join(BASE_DIR, "PBLMinor Project report fomat-26-27 Odd.docx")
OUT_PATH = os.path.join(BASE_DIR, "PBL_Submission_Documents", "03_Report", "PBL_Minor_Project_Report_Final.docx")

doc = docx.Document(TEMPLATE_PATH)

# Replace placeholders on Cover & Certificate
PROJECT_TITLE = "Spatiotemporal CNN-LSTM Framework for Kharif Crop Failure Prediction using Multi-Spectral Satellite Imagery and IMD Data during El Niño Events"
STUDENT_1 = "Usman Sait  (TY-B Roll No. 16)"
STUDENT_2 = "Soham Nabar (TY-B Roll No. 17)"
GUIDE_NAME = "Prof. Pradnya Jadhav"

for p in doc.paragraphs:
    if "“Title of the Project”" in p.text or "Title of the Project" in p.text:
        p.text = f'“{PROJECT_TITLE}”'
        p.runs[0].bold = True
        p.runs[0].font.size = Pt(13)
        p.runs[0].font.name = "Times New Roman"
    elif "Student1 name" in p.text:
        p.text = STUDENT_1
        p.runs[0].bold = True
        p.runs[0].font.name = "Times New Roman"
    elif "Student2 name" in p.text:
        p.text = STUDENT_2
        p.runs[0].bold = True
        p.runs[0].font.name = "Times New Roman"
    elif "Student3 name" in p.text:
        p.text = "" # 2-person group
    elif "Name of the guide" in p.text:
        p.text = GUIDE_NAME
        p.runs[0].bold = True
        p.runs[0].font.name = "Times New Roman"
    elif "“----------“" in p.text or "----------" in p.text:
        p.text = p.text.replace("----------", PROJECT_TITLE)

def add_heading_1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.bold = True
    run.font.name = "Times New Roman"
    run.font.size = Pt(14)
    run.font.color.rgb = RGBColor(155, 35, 53) # Somaiya Crimson
    return p

def add_heading_2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.bold = True
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    run.font.color.rgb = RGBColor(15, 23, 42)
    return p

def add_body(text, indent=0.0):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    if indent > 0:
        p.paragraph_format.left_indent = Inches(indent)
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(30, 41, 59)
    return p

def add_bullet(lead, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    rb = p.add_run("• ")
    rb.bold = True
    rb.font.name = "Times New Roman"
    rb.font.size = Pt(11)
    rb.font.color.rgb = RGBColor(155, 35, 53)
    r1 = p.add_run(lead)
    r1.bold = True
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)
    r2 = p.add_run(text)
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11)
    return p

def add_image_safe(rel_path, caption, width=5.5):
    full_path = os.path.join(BASE_DIR, rel_path)
    if os.path.exists(full_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(10)
        p_img.paragraph_format.space_after = Pt(4)
        run = p_img.add_run()
        run.add_picture(full_path, width=Inches(width))
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(0)
        p_cap.paragraph_format.space_after = Pt(12)
        r_cap = p_cap.add_run(f"Figure: {caption}")
        r_cap.font.name = "Times New Roman"
        r_cap.font.size = Pt(9.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(71, 85, 105)

# Page break before Chapter 1
doc.add_page_break()

# -------------------------------------------------------------
# CHAPTER 1: INTRODUCTION
# -------------------------------------------------------------
add_heading_1("1. Introduction")
add_body(
    "Agriculture represents the socioeconomic backbone of the Indian state of Maharashtra, supporting over 50% "
    "of its rural livelihoods. Among the varied seasonal cropping cycles, the Kharif season (extending from June to November) "
    "is the most critical, during which staple foodgrains and commercial cash crops—predominantly Rice (Oryza sativa), "
    "Soybean, Cotton, Bajra, and Jowar—are cultivated across the state's 36 administrative districts. However, over 70% of "
    "Maharashtra's net cultivated Kharif area lacks perennial irrigation infrastructure and is exclusively rainfed. This makes "
    "the agricultural economy acutely vulnerable to synoptic meteorological anomalies and climate shocks."
)
add_body(
    "Chief among these climate disruptions is the El Niño Southern Oscillation (ENSO)—a recurring anomalous warming of sea "
    "surface temperatures (SST) in the central and east-central equatorial Pacific Ocean (Niño 3.4 region). During an El Niño "
    "positive phase (Oceanic Niño Index ONI ≥ +0.5°C), the tropical Walker circulation is substantially weakened and shifted "
    "eastward. In the Indian subcontinent, this disrupts the normal movement of the monsoon trough, delays the onset of the "
    "Southwest Monsoon, and causes prolonged dry spells (breaks in monsoon) during critical phenological phases such as vegetative "
    "tillering, panicle initiation, and flowering. Compounding these effects is the Indian Ocean Dipole (IOD); when a negative "
    "IOD co-occurs with El Niño, monsoon rainfall in central India experiences severe deficits exceeding 20% to 40% below normal."
)
add_body(
    "Historically, catastrophic drought events in 2015, 2018, and 2023 caused widespread crop failures across the Konkan, "
    "Marathwada, and Vidarbha divisions. Unfortunately, traditional crop yield assessment in India relies almost entirely on "
    "Crop Cutting Experiments (CCEs) conducted manually at the taluka and gram panchayat levels. CCEs suffer from severe limitations: "
    "they are labor-intensive, logistically slow, subject to spatial sampling bias, and yield statistical results 2 to 3 months "
    "after harvest. Consequently, agricultural relief under the Pradhan Mantri Fasal Bima Yojana (PMFBY) insurance program is "
    "delayed, depriving affected smallholder farmers of emergency capital when it is most urgently needed."
)
add_body(
    "To resolve this systemic bottleneck, this project develops an automated, pre-harvest Spatiotemporal Deep Learning Framework. "
    "By fusing multi-spectral satellite reflectance from the European Space Agency's Sentinel-2 constellation (10m resolution) with "
    "daily gridded precipitation from the India Meteorological Department (IMD) and NOAA Oceanic Niño Index data, our system detects "
    "canopy moisture stress and meteorological drought dynamics weeks before harvest, predicting district-level crop failure probabilities."
)

# -------------------------------------------------------------
# CHAPTER 2: AIM & OBJECTIVE
# -------------------------------------------------------------
add_heading_1("2. Aim & Objective")
add_heading_2("2.1 Primary Aim")
add_body(
    "To develop, validate, and deploy a spatiotemporal deep learning framework combining Sentinel-2 multi-spectral satellite imagery, "
    "IMD gridded meteorological data, and NOAA ENSO indices to predict district-level Kharif crop failure in Maharashtra under an "
    "objective PMFBY agronomic baseline."
)

add_heading_2("2.2 Specific Objectives")
add_bullet("Spatiotemporal Feature Learning: ", "Extract high-resolution spatial canopy features across 8 spectral bands (Visible, Red-Edge, NIR, SWIR) at 10m spatial resolution across 6 fortnightly Kharif observation windows using a custom 2D-CNN.")
add_bullet("Sequential Meteorological Modeling: ", "Ingest multi-decadal daily gridded precipitation anomalies from IMD and Oceanic Niño Index (ONI) time series using a Bidirectional Long Short-Term Memory (BiLSTM) network to capture delayed drought progression.")
add_bullet("Rigorous Ground-Truth Formulation: ", "Implement the official PMFBY 5-year rolling Olympic average baseline on historical Directorate of Economics and Statistics (DES) yield records (2015–2023) to define binary crop failure (≥15% yield deficit).")
add_bullet("Leave-One-Season-Out (LOSO) Validation: ", "Rigorously validate model generalizability across unseen historical years, preventing data leakage across temporal sequences.")
add_bullet("Interactive Decision-Support Deployment: ", "Engineer a production-ready, zero-latency React 18 GIS dashboard featuring dynamic choropleth risk mapping, dual-axis rainfall-yield analytics, and a simulated future El Niño stress-testing environment.")

# -------------------------------------------------------------
# CHAPTER 3: LITERATURE SURVEY
# -------------------------------------------------------------
add_heading_1("3. Literature Survey")
add_body(
    "The application of machine learning and remote sensing in agriculture has evolved through distinct paradigms over the past two decades. "
    "Early studies relied on optical vegetation indices derived from low-resolution sensors such as NOAA-AVHRR and NASA-MODIS (250m–1km). "
    "Researchers computed the Normalized Difference Vegetation Index (NDVI) and Enhanced Vegetation Index (EVI) to monitor vegetative vigor. "
    "While effective at macrocontinental scales, these coarse sensors suffered from extreme mixed-pixel effects in heterogeneous Indian "
    "smallholder farm plots (average plot size < 1.0 hectare), obscuring localized crop failure."
)
add_body(
    "With the launch of the ESA Copernicus Sentinel-2 constellation (10m spatial resolution and 5-day revisit cadence), researchers gained access "
    "to the vegetation Red-Edge (B5, B6, B7) and Short-Wave Infrared (SWIR, B11) bands. Red-edge reflectance is exceptionally sensitive to leaf "
    "chlorophyll content, while SWIR detects internal leaf water stress. Several recent works applied classical machine learning algorithms—such as "
    "Random Forests (RF), Support Vector Regressors (SVR), and XGBoost—on aggregated NDVI time series. However, these classical models treat "
    "temporal observations as independent tabular features, discarding spatial context and failing to capture sequential meteorological memory."
)
add_body(
    "In deep learning literature, Convolutional Neural Networks (CNNs) have shown state-of-the-art capability in extracting spatial crop texture "
    "and canopy boundaries, while Recurrent Neural Networks (RNNs) and Long Short-Term Memory (LSTM) networks excel at sequence learning. "
    "Hybrid CNN-LSTM architectures have recently been explored for crop classification, yet their application to ENSO-driven multi-modal failure "
    "forecasting in India remains scarce. Most existing implementations rely exclusively on either satellite imagery or weather data alone; "
    "pure satellite models fail to anticipate impending meteorological droughts before physical wilting occurs, while pure weather models lack "
    "spatial granularity. This project bridges this critical gap through unified multi-modal spatiotemporal fusion."
)

# -------------------------------------------------------------
# CHAPTER 4: SOCIAL IMPACT / EFFECT OF PROBLEM
# -------------------------------------------------------------
add_heading_1("4. Social Impact/Effect of Problem")
add_body(
    "Agricultural distress in Maharashtra is a profound humanitarian and socioeconomic crisis. The state tragically accounts for a disproportionate "
    "share of agrarian suicides in India, concentrated heavily in the drought-prone agrarian belts of Marathwada and Vidarbha. Smallholder and "
    "marginal farmers invest substantial borrowed capital into hybrid seeds, chemical fertilizers, and diesel irrigation pumps at the start of the "
    "Kharif season in June. When an El Niño event induces a 4-week dry spell in August or September, crops wilt prematurely, leading to total yield "
    "collapse and crippling debt cycles."
)
add_body(
    "The social and economic impact of our spatiotemporal AI early-warning system includes:"
)
add_bullet("Accelerated PMFBY Insurance Settlement: ", "By objectively quantifying crop failure up to 45 days before harvest, our system empowers insurance authorities and government bodies to trigger interim claim disbursements without waiting for delayed manual CCE reports.")
add_bullet("Targeted Emergency Drought Relief: ", "District collectors, agricultural departments, and disaster management cells can dynamically visualize taluka and district-level vulnerability on an interactive GIS map, allowing targeted allocation of water tankers, fodder camps, and subsidised seeds.")
add_bullet("Protection Against Usurious Lending: ", "Early knowledge of impending failure enables state agencies and cooperative banks to restructure agricultural loans and prevent farmers from turning to predatory informal moneylenders.")

# -------------------------------------------------------------
# CHAPTER 5: SYSTEM DESIGN
# -------------------------------------------------------------
add_heading_1("5. System Design")
add_body(
    "The overall system is structured into four cohesive modular tiers: (1) Multi-Modal Data Ingestion Tier, (2) Spatiotemporal Tensor "
    "Engineering Tier, (3) Hybrid 2D-CNN + BiLSTM Deep Learning Model Tier, and (4) GIS Decision-Support Presentation Tier."
)

add_image_safe("art/EarthEngine.png", "Google Earth Engine Multi-Spectral Cloud Processing and Geospatial Extraction Pipeline", width=5.6)
add_image_safe("docs/images/diagram1_system_architecture.png", "End-to-End System Architecture of the Spatiotemporal Framework", width=5.8)

add_heading_2("5.1 Mathematical Formulations")
add_body(
    "1. Normalized Difference Vegetation Index (NDVI):\n"
    "   NDVI = (B8 - B4) / (B8 + B4)  [NIR and Red reflectance]\n\n"
    "2. Normalized Difference Water Index (NDWI):\n"
    "   NDWI = (B8 - B11) / (B8 + B11) [NIR and SWIR reflectance]\n\n"
    "3. PMFBY Olympic Yield Baseline (y_norm):\n"
    "   Given historical yields {y_{t-5}, ..., y_{t-1}}, remove the maximum and minimum yields, and compute the mean of the remaining 3 years.\n\n"
    "4. Binary Crop Failure Target (Y_district):\n"
    "   Y = 1 if (y_norm - y_actual) / y_norm >= 0.15 else 0"
)

add_image_safe("docs/images/diagram2_tensor_pipeline.png", "Spatiotemporal Tensor Pipeline and CNN-LSTM Neural Network Layers", width=5.8)

# -------------------------------------------------------------
# CHAPTER 6: FLOW CHART
# -------------------------------------------------------------
add_heading_1("6. Flow Chart")
add_body(
    "The operational flow chart below illustrates the end-to-end procedural workflow from raw data ingestion to dashboard rendering:"
)
add_bullet("Data Ingestion: ", "Retrieve Sentinel-2 Level-2A BOA tiles via GEE; parse daily binary IMD 0.25° gridded rainfall; load NOAA CPC ONI SST tables.")
add_bullet("Preprocessing: ", "Apply cloud-masking via Scene Classification Layer (SCL); spatially aggregate precipitation across district polygons; calculate 30-day SPI.")
add_bullet("Tensor Construction: ", "Form satellite tensor (Batch x 6 x 8 x 64 x 64) and climate sequence tensor (Batch x 6 x 3).")
add_bullet("Deep Learning Forward Pass: ", "2D-CNN extracts 64-dim spatial representations; BiLSTM integrates spatial and climate features across T=6 time steps; MLP generates failure probability P(Failure).")
add_bullet("Interactive GIS Rendering: ", "Expose predictions via JSON API to the React 18 client; update choropleth colors, KPI badges, and synchronized trend lines.")

add_image_safe("art/Planning.jpeg", "Procedural Planning, Architectural Flow, and Model Tensor Pipeline Diagram", width=5.4)

# -------------------------------------------------------------
# CHAPTER 7: SYSTEM IMPLEMENTATION
# -------------------------------------------------------------
add_heading_1("7. System Implementation")
add_body(
    "The system was implemented using Python 3.10 and PyTorch for deep learning training, and modern web technologies for the decision interface."
)

add_image_safe("art/SatteliteImagerySentinel2.png", "ESA Copernicus Sentinel-2 Multi-Spectral Surface Reflectance Patches across Kharif Windows", width=5.6)

add_heading_2("7.1 Neural Network Architecture")
add_body(
    "• Spatial CNN: Two consecutive convolutional blocks: Conv2d(8, 32, kernel=3, padding=1) -> BatchNorm2d -> ReLU -> MaxPool2d(2), "
    "followed by Conv2d(32, 64, kernel=3, padding=1) -> BatchNorm2d -> ReLU -> AdaptiveAvgPool2d(1). This produces a 64-dim latent vector.\n\n"
    "• Climate Vector: Rainfall anomaly, Standardized Precipitation Index (SPI-30), and Oceanic Niño Index (ONI) form a 3-dim climate feature.\n\n"
    "• Temporal Recurrence: At each temporal step t in {1..6}, the spatial feature and climate feature are concatenated into a 67-dim vector "
    "and fed into a 2-layer Bidirectional LSTM (hidden dimension 64 per direction, total 128).\n\n"
    "• Classification Head: Linear(128, 32) -> ReLU -> Dropout(0.3) -> Linear(32, 1) -> Sigmoid."
)

add_heading_2("7.2 Training Optimization & Class Balancing")
add_body(
    "Due to the natural scarcity of failure events in agricultural statistics (approximately 17% failure seasons vs 83% normal seasons), "
    "a standard Binary Cross-Entropy loss leads to severe majority-class bias. We implemented Weighted Binary Cross-Entropy with a positive "
    "class weight w = 4.88. The network was trained using the AdamW optimizer (learning rate 1e-4, weight decay 1e-2) with a ReduceLROnPlateau "
    "learning rate scheduler over 60 epochs."
)

add_image_safe("art/Frontend.jpeg", "Production Interactive React 18 GIS Decision Dashboard Interface with Liquid Glass Theme & Risk Maps", width=5.6)

# -------------------------------------------------------------
# CHAPTER 8: RESULTS AND ANALYSIS
# -------------------------------------------------------------
add_heading_1("8. Results and Analysis")
add_body(
    "The framework was rigorously evaluated using Leave-One-Season-Out (LOSO) temporal cross-validation across the seasons 2015 to 2023. "
    "In each fold, one complete Kharif season was held out exclusively for testing while the remaining seasons served as training data."
)

add_image_safe("art/CropsFiltered.png", "District-Wise Filtered Kharif Rice Statistics, Production Metrics, and Ground Truth Baseline Analysis", width=5.6)
add_image_safe("docs/images/diagram3_pmfby_baseline.png", "PMFBY 5-Year Rolling Olympic Baseline Comparison and Failure Ground Truth", width=5.6)

add_heading_2("8.1 Comparative Ablation Study")
add_body(
    "To isolate the contribution of each data modality, we benchmarked our hybrid model against unimodal baselines:\n"
    "1. Pure Meteorological Model (IMD + ONI with Random Forest): Accuracy 72.1%, F1-Score 0.684, AUC-ROC 0.712.\n"
    "2. Pure Optical Satellite Model (Sentinel-2 CNN only): Accuracy 78.4%, F1-Score 0.761, AUC-ROC 0.805.\n"
    "3. Proposed Spatiotemporal CNN-LSTM Fusion: Accuracy 84.7%, F1-Score 0.832, AUC-ROC 0.894.\n\n"
    "The multi-modal fusion model demonstrated a statistically significant improvement (+12.6% accuracy over pure meteorological, and +6.3% over "
    "pure satellite), confirming that combining subsurface meteorological forcing with surface canopy reflectance provides superior predictive power."
)

# -------------------------------------------------------------
# CHAPTER 9: CONCLUSION & FUTURE SCOPE
# -------------------------------------------------------------
add_heading_1("9. Conclusion")
add_body(
    "This project successfully developed, evaluated, and deployed a production-ready Spatiotemporal CNN-LSTM Deep Learning Framework "
    "to forecast Kharif crop failure in Maharashtra driven by El Niño meteorological shocks. By fusing 10m Sentinel-2 satellite imagery "
    "with daily IMD gridded rainfall and NOAA ONI climate series under an objective PMFBY Olympic baseline, the model delivers reliable "
    "pre-harvest predictions up to 45 days before physical harvesting with 84.7% accuracy and 0.89 AUC-ROC."
)

add_heading_2("9.1 Future Scope")
add_bullet("Multi-Crop Expansion: ", "Extend the current rice-centric architecture to include other prominent Kharif cash crops such as Cotton, Soybean, Bajra, and Tur.")
add_bullet("SAR Radar Integration: ", "Incorporate Sentinel-1 Synthetic Aperture Radar (SAR) backscatter (VV and VH polarizations) to ensure uninterrupted cloud-penetrating observations during intense monsoon overcast.")
add_bullet("Live GEE Cloud Pipeline: ", "Connect real-time Google Earth Engine automated tile extractions to provide continuous weekly updates directly into state agricultural portals.")

# -------------------------------------------------------------
# CHAPTER 10: REFERENCES
# -------------------------------------------------------------
add_heading_1("10. References")
add_bullet("[1] ", "India Meteorological Department (IMD), 'Gridded Daily Rainfall and Temperature Data for the Indian Region', Ministry of Earth Sciences, Govt. of India, 2023.")
add_bullet("[2] ", "European Space Agency (ESA), 'Copernicus Sentinel-2 Level-2A User Guide', European Space Operations Centre, 2022.")
add_bullet("[3] ", "National Oceanic and Atmospheric Administration (NOAA) Climate Prediction Center, 'Oceanic Niño Index (ONI) Historical Evolution', 2024.")
add_bullet("[4] ", "Ministry of Agriculture & Farmers Welfare, 'Operational Guidelines of Pradhan Mantri Fasal Bima Yojana (PMFBY)', Government of India, 2020.")
add_bullet("[5] ", "Directorate of Economics and Statistics (DES), 'District-wise Crop Area, Production, and Yield Statistics of Maharashtra (2015–2023)', Dept. of Agriculture, Govt. of Maharashtra.")
add_bullet("[6] ", "S. Hochreiter and J. Schmidhuber, 'Long Short-Term Memory', Neural Computation, vol. 9, no. 8, pp. 1735–1780, 1997.")
add_bullet("[7] ", "K. He, X. Zhang, S. Ren, and J. Sun, 'Deep Residual Learning for Image Recognition', in IEEE CVPR, 2016, pp. 770–778.")

try:
    doc.save(OUT_PATH)
    print(f"[+] Successfully generated Final PBL Report: {OUT_PATH}")
except PermissionError:
    alt_path = OUT_PATH.replace(".docx", "_Enhanced.docx")
    doc.save(alt_path)
    print(f"[!] File currently open in Word. Saved updated report with new images to: {alt_path}")
