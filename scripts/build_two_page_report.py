"""
Generate 2-Page Extended Project Summary Report for PBL Submission
Using the renamed context-verified images in art/
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART_DIR = os.path.join(BASE_DIR, "art")
TEMPLATE_PATH = os.path.join(BASE_DIR, "Project Two  page report.docx")
OUT_DOCX = os.path.join(BASE_DIR, "PBL_Submission_Documents", "01_One_Page_Document", "Project_One_Page_Summary.docx")

doc = docx.Document(TEMPLATE_PATH)

# Configure tight 0.5 in margins to fit the 2-page format cleanly
for sec in doc.sections:
    sec.top_margin = Inches(0.5)
    sec.bottom_margin = Inches(0.5)
    sec.left_margin = Inches(0.6)
    sec.right_margin = Inches(0.6)

# Clear existing paragraphs
for p in list(doc.paragraphs):
    p._element.getparent().remove(p._element)

def add_p(text="", bold=False, italic=False, size=10, color=RGBColor(0,0,0), align=WD_ALIGN_PARAGRAPH.LEFT, before=0, after=2, line=1.05):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = line
    if text:
        r = p.add_run(text)
        r.bold = bold
        r.italic = italic
        r.font.name = "Arial"
        r.font.size = Pt(size)
        r.font.color.rgb = color
    return p

def add_lead(prefix, text, size=9.0, before=1, after=1.5):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.05
    r1 = p.add_run(prefix)
    r1.bold = True
    r1.font.name = "Arial"
    r1.font.size = Pt(size)
    r1.font.color.rgb = RGBColor(15, 23, 42)
    r2 = p.add_run(text)
    r2.font.name = "Arial"
    r2.font.size = Pt(size)
    r2.font.color.rgb = RGBColor(30, 41, 59)
    return p

def add_bullet(prefix, text, size=8.5, before=0, after=1.5):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.18)
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.05
    rb = p.add_run("• ")
    rb.bold = True
    rb.font.name = "Arial"
    rb.font.size = Pt(size)
    rb.font.color.rgb = RGBColor(155, 35, 53)
    r1 = p.add_run(prefix)
    r1.bold = True
    r1.font.name = "Arial"
    r1.font.size = Pt(size)
    r1.font.color.rgb = RGBColor(15, 23, 42)
    r2 = p.add_run(text)
    r2.font.name = "Arial"
    r2.font.size = Pt(size)
    r2.font.color.rgb = RGBColor(30, 41, 59)
    return p

def add_image_card(img_rel_path, caption, width=5.8):
    full_path = os.path.join(BASE_DIR, img_rel_path)
    if os.path.exists(full_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(3)
        p_img.paragraph_format.space_after = Pt(1)
        r = p_img.add_run()
        r.add_picture(full_path, width=Inches(width))
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(0)
        p_cap.paragraph_format.space_after = Pt(4)
        rc = p_cap.add_run(f"Figure: {caption}")
        rc.font.name = "Arial"
        rc.font.size = Pt(8.0)
        rc.font.italic = True
        rc.font.color.rgb = RGBColor(71, 85, 105)

# ================= PAGE 1 =================
add_p("K. J. Somaiya Institute of Technology", bold=True, size=13, color=RGBColor(155, 35, 53), align=WD_ALIGN_PARAGRAPH.CENTER, after=1)
add_p("Department of Artificial Intelligence and Data Science", bold=True, size=10, align=WD_ALIGN_PARAGRAPH.CENTER, after=1)
add_p("Project-Based Learning (PBL) – Two-Page Extended Project Summary Report", bold=True, size=10.5, color=RGBColor(2, 132, 199), align=WD_ALIGN_PARAGRAPH.CENTER, after=1)
add_p("Academic Year: 2026–2027   |   Semester: V (T.Y. AI&DS)   |   Course: PBL Minor Project Lab-1", italic=True, size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER, after=5)

add_p("1. PROJECT DATA", bold=True, size=9.5, color=RGBColor(15, 23, 42), before=2, after=1)
add_lead("Project Title: ", "Spatiotemporal CNN-LSTM Framework for Kharif Crop Failure Prediction using Multi-Spectral Satellite Imagery and IMD Data during El Niño Events")
add_lead("Project Domain: ", "Deep Learning, Remote Sensing & Geospatial Agricultural Intelligence")
add_lead("Project Guide: ", "Prof. Pradnya Jadhav")
add_lead("Team Members: ", "Usman Sait (Roll No. 16, TY-B AI&DS), Soham Nabar (Roll No. 17, TY-B AI&DS)")

add_p("2. EXECUTIVE SUMMARY", bold=True, size=9.5, color=RGBColor(15, 23, 42), before=3, after=1)
add_p("This project delivers an operational deep learning system and interactive GIS decision-support platform to predict Kharif rice crop failure across Maharashtra's 36 districts during climate-stressed El Niño years. By fusing multi-temporal Sentinel-2 (10m) multi-spectral imagery across 6 observation windows with IMD gridded daily precipitation anomalies and NOAA Oceanic Niño Index (ONI) series, our hybrid 2D-CNN + BiLSTM neural network accurately captures spatial canopy stress and temporal drought progression, achieving 84.7% accuracy and 0.832 F1-score under Leave-One-Season-Out (LOSO) temporal validation.", size=8.5, after=3)

add_p("3. PROBLEM STATEMENT", bold=True, size=9.5, color=RGBColor(15, 23, 42), before=3, after=1)
add_p("Over 70% of Maharashtra's Kharif cultivation is rainfed and vulnerable to climate shocks from El Niño events. Conventional yield estimation relies on manual post-harvest Crop Cutting Experiments (CCEs), arriving 2–3 months too late for timely crop insurance payouts (PMFBY) or emergency relief. Existing machine learning models lack spatial canopy awareness or fail to integrate sequential meteorological forcing, creating an urgent need for an automated, pre-harvest, multi-modal early-warning system.", size=8.5, after=3)

add_p("4. KEY OBJECTIVES", bold=True, size=9.5, color=RGBColor(15, 23, 42), before=3, after=1)
add_bullet("Spatiotemporal Feature Learning: ", "Extract multi-spectral canopy reflectance features (8 bands, 10m) across 6 fortnightly Kharif observation windows using a custom 2D-CNN.")
add_bullet("Meteorological Sequence Encoding: ", "Model sequential monsoon progression, dry spells, and ENSO climate anomalies via Bidirectional Long Short-Term Memory (BiLSTM).")
add_bullet("Agronomic Ground Truth Formulation: ", "Establish ground-truth failure labels using the official PMFBY 5-year rolling Olympic baseline (≥15% yield deficit relative to historical norms).")
add_bullet("Interactive Decision Support: ", "Deploy a zero-latency React 18 GIS choropleth dashboard with live scenario testing and rainfall-yield trend visualizer.")

add_p("5. METHODOLOGY & TECH STACK", bold=True, size=9.5, color=RGBColor(15, 23, 42), before=3, after=1)
add_bullet("Algorithms/Models: ", "Spatiotemporal 2D-CNN (Conv2d, BatchNorm, ReLU, MaxPool) + Bidirectional LSTM (hidden dim 64, dropout 0.3) + MLP Binary Classifier (Sigmoid).")
add_bullet("Tools & Frameworks: ", "PyTorch, Python 3.10+, React 18, TypeScript, Vite, TailwindCSS, Leaflet/GeoJSON, Recharts, GDAL/Rasterio, Google Earth Engine API.")
add_bullet("Datasets Used: ", "ESA Sentinel-2 L2A (10m BOA reflectance), IMD Gridded Rainfall (0.25° daily), NOAA CPC ONI SST data, DES Maharashtra Kharif Rice Yields (2015–2023).")
add_bullet("Hardware/Environment: ", "NVIDIA CUDA GPU acceleration, Hugging Face Hub Dataset (3.14 GB raster hosting), Git LFS, GitHub Pages.")

# ================= PAGE 2 (Page Break) =================
doc.add_page_break()

add_p("PROJECT IMPLEMENTATION & VISUAL SHOWCASE", bold=True, size=10, color=RGBColor(155, 35, 53), align=WD_ALIGN_PARAGRAPH.CENTER, before=2, after=3)

# Insert Satellite Imagery from art/
add_image_card("art/SatteliteImagerySentinel2.png", "ESA Sentinel-2 Multi-Spectral (10m) BOA Surface Reflectance across Kharif Phenological Windows", width=5.6)

# Insert Live Frontend Dashboard from art/
add_image_card("art/Frontend.jpeg", "Production React 18 GIS Decision Dashboard with Maharashtra Choropleth Risk Classification & KPI Metrics", width=5.6)

add_p("6. OUTCOMES & DELIVERABLES", bold=True, size=9.5, color=RGBColor(15, 23, 42), before=3, after=1)
add_bullet("Working Prototype & Dashboard: ", "Production-ready React 18 GIS dashboard with district choropleths, 6 KPI cards, synchronized climate docks, and future El Niño simulation mode.")
add_bullet("Code & Dataset Repositories: ", "GitHub: https://github.com/usmanssait/ElninoPBLProject | Hugging Face: https://huggingface.co/datasets/UsmanSait/elnino-crop-failure-pbl")
add_bullet("Key Findings: ", "Multi-modal fusion beats purely meteorological baselines (AUC-ROC 0.89 vs 0.71). Satellite vegetation stress in August-September provides reliable failure warnings up to 45 days prior to harvest.")

# Guide Signature Block
p_sig = doc.add_paragraph()
p_sig.paragraph_format.space_before = Pt(8)
p_sig.paragraph_format.space_after = Pt(0)
r_sig = p_sig.add_run("Project Guide Name & Signature: Prof. Pradnya Jadhav   ______________________              Date: __________________")
r_sig.font.name = "Arial"
r_sig.font.size = Pt(9.0)
r_sig.bold = True

doc.save(OUT_DOCX)
print(f"[+] Successfully generated 2-Page Extended Report: {OUT_DOCX}")
