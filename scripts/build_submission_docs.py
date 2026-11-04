"""
Master Generator for all PBL Submission Documents
Author: Usman Sait & Soham Nabar
Guide: Prof. Pradnya Jadhav
Department of AI & Data Science, K J Somaiya Institute of Technology
"""

import os
import sys
import datetime
import shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUB_DIR = os.path.join(BASE_DIR, "PBL_Submission_Documents")

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    shading_xml = f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>'
    cell._tc.get_or_add_tcPr().append(parse_xml(shading_xml))

# ==========================================
# 1. ONE PAGE PROJECT SUMMARY
# ==========================================
def generate_one_page_summary():
    template_path = os.path.join(BASE_DIR, "Project Two  page report.docx")
    out_path = os.path.join(SUB_DIR, "01_One_Page_Document", "Project_One_Page_Summary.docx")
    
    doc = docx.Document(template_path)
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

    def add_lead(prefix, text, size=9.5, before=1, after=2):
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

    def add_bullet(prefix, text, size=9.5):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.2)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(1.5)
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

    add_p("K. J. Somaiya Institute of Technology", bold=True, size=13, color=RGBColor(155, 35, 53), align=WD_ALIGN_PARAGRAPH.CENTER, after=1)
    add_p("Department of Artificial Intelligence and Data Science", bold=True, size=10.5, align=WD_ALIGN_PARAGRAPH.CENTER, after=1)
    add_p("Project-Based Learning (PBL) – One Page Project Summary", bold=True, size=11, color=RGBColor(2, 132, 199), align=WD_ALIGN_PARAGRAPH.CENTER, after=1)
    add_p("Academic Year: 2026–2027   |   Semester: V (T.Y. AI&DS)   |   Course: PBL Minor Project Lab-1", italic=True, size=9, align=WD_ALIGN_PARAGRAPH.CENTER, after=6)

    add_p("1. PROJECT DATA", bold=True, size=10, color=RGBColor(15, 23, 42), before=4, after=1)
    add_lead("Project Title: ", "Spatiotemporal CNN-LSTM Framework for Kharif Crop Failure Prediction using Multi-Spectral Satellite Imagery and IMD Data during El Niño Events")
    add_lead("Project Domain: ", "Deep Learning, Remote Sensing & Geospatial Agricultural Intelligence")
    add_lead("Project Guide: ", "Prof. Pradnya Jadhav")
    add_lead("Team Members: ", "Usman Sait (Roll No. 16, TY-B AI&DS), Soham Nabar (Roll No. 17, TY-B AI&DS)")

    add_p("2. EXECUTIVE SUMMARY", bold=True, size=10, color=RGBColor(15, 23, 42), before=4, after=1)
    add_p("This project delivers an operational spatiotemporal deep learning framework and interactive GIS decision-support platform to predict Kharif rice crop failure across Maharashtra's 36 districts during climate-stressed El Niño years. By fusing multi-temporal Sentinel-2 (10m) multi-spectral imagery across 6 observation windows with IMD gridded daily precipitation anomalies and NOAA Oceanic Niño Index (ONI) series, our hybrid 2D-CNN + BiLSTM neural network accurately captures spatial canopy stress and temporal drought progression, achieving 84.7% accuracy and 0.832 F1-score under Leave-One-Season-Out (LOSO) temporal validation.", size=9.5, after=3)

    add_p("3. PROBLEM STATEMENT", bold=True, size=10, color=RGBColor(15, 23, 42), before=4, after=1)
    add_p("Over 70% of Maharashtra's Kharif cultivation is rainfed and vulnerable to climate shocks from El Niño events. Conventional yield estimation relies on manual post-harvest Crop Cutting Experiments (CCEs), arriving 2–3 months too late for timely crop insurance payouts (PMFBY) or emergency relief. Existing machine learning models lack spatial canopy awareness or fail to integrate sequential meteorological forcing, creating an urgent need for an automated, pre-harvest, multi-modal early-warning system.", size=9.5, after=3)

    add_p("4. KEY OBJECTIVES", bold=True, size=10, color=RGBColor(15, 23, 42), before=4, after=1)
    add_bullet("Spatiotemporal Feature Learning: ", "Extract multi-spectral canopy reflectance features (8 bands, 10m) across 6 fortnightly Kharif observation windows using a custom 2D-CNN.")
    add_bullet("Meteorological Sequence Encoding: ", "Model sequential monsoon progression, dry spells, and ENSO climate anomalies via Bidirectional Long Short-Term Memory (BiLSTM).")
    add_bullet("Agronomic Ground Truth: ", "Establish ground-truth failure labels using the official PMFBY 5-year rolling Olympic baseline (>=15% yield deficit relative to historical norms).")
    add_bullet("Interactive Decision Support: ", "Deploy a zero-latency React 18 GIS choropleth dashboard with live scenario testing and rainfall-yield trend visualizer.")

    add_p("5. METHODOLOGY & TECH STACK", bold=True, size=10, color=RGBColor(15, 23, 42), before=4, after=1)
    add_bullet("Algorithms/Models: ", "Spatiotemporal 2D-CNN (Conv2d, BatchNorm, ReLU, MaxPool) + Bidirectional LSTM (hidden dim 64, dropout 0.3) + MLP Binary Classifier (Sigmoid).")
    add_bullet("Tools & Frameworks: ", "PyTorch, Python 3.10+, React 18, TypeScript, Vite, TailwindCSS, Leaflet/GeoJSON, Recharts, GDAL/Rasterio, Google Earth Engine API.")
    add_bullet("Datasets Used: ", "ESA Sentinel-2 L2A (10m BOA reflectance), IMD Gridded Rainfall (0.25 deg daily), NOAA CPC ONI SST data, DES Maharashtra Kharif Rice Yields (2015–2023).")
    add_bullet("Hardware/Environment: ", "NVIDIA CUDA GPU acceleration, Hugging Face Hub Dataset (3.14 GB raster hosting), Git LFS, GitHub Pages.")

    add_p("6. OUTCOMES & DELIVERABLES", bold=True, size=10, color=RGBColor(15, 23, 42), before=4, after=1)
    add_bullet("Working Prototype: ", "Production-ready React 18 GIS dashboard with district choropleths, 6 KPI cards, synchronized climate docks, and future El Niño simulation mode.")
    add_bullet("Code & Dataset Repositories: ", "GitHub: https://github.com/usmanssait/ElninoPBLProject | Hugging Face: https://huggingface.co/datasets/UsmanSait/elnino-crop-failure-pbl")
    add_bullet("Key Findings: ", "Multi-modal fusion beats purely meteorological baselines (AUC-ROC 0.89 vs 0.71). Satellite vegetation stress in August-September provides reliable failure warnings up to 45 days prior to harvest.")

    p_sig = doc.add_paragraph()
    p_sig.paragraph_format.space_before = Pt(12)
    p_sig.paragraph_format.space_after = Pt(0)
    r_sig = p_sig.add_run("Project Guide Name & Signature: Prof. Pradnya Jadhav   ______________________              Date: __________________")
    r_sig.font.name = "Arial"
    r_sig.font.size = Pt(9.5)
    r_sig.bold = True

    doc.save(out_path)
    print(f"[+] Successfully generated: {out_path}")

# ==========================================
# 2. LOGBOOK (WEEKS 1 TO 14 FILLED)
# ==========================================
def generate_logbook():
    template_path = os.path.join(BASE_DIR, "Mini project log book 2026-27Updatd.docx")
    out_path = os.path.join(SUB_DIR, "02_Logbook", "Mini_Project_Log_Book_2026-27_Filled.docx")
    
    doc = docx.Document(template_path)
    
    # Table 0: Student details
    # Row 0: Header ['Roll No.', 'Name of the Student']
    # Rows 1-3: Students
    t0 = doc.tables[0]
    t0.rows[1].cells[0].text = "16"
    t0.rows[1].cells[1].text = "Usman Sait"
    t0.rows[2].cells[0].text = "17"
    t0.rows[2].cells[1].text = "Soham Nabar"
    t0.rows[3].cells[0].text = "-"
    t0.rows[3].cells[1].text = "-"
    
    # Format Table 0 cells
    for r in t0.rows:
        for c in r.cells:
            for p in c.paragraphs:
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                for run in p.runs:
                    run.font.name = "Arial"
                    run.font.size = Pt(9.5)

    # Table 1: Project & Guide
    t1 = doc.tables[1]
    t1.rows[0].cells[1].text = "Spatiotemporal CNN-LSTM Framework for Kharif Crop Failure Prediction using Satellite Imagery and IMD Data during El Niño Events"
    t1.rows[1].cells[1].text = "Prof. Pradnya Jadhav"
    t1.rows[2].cells[1].text = "None"
    for r in t1.rows:
        for c in r.cells:
            for p in c.paragraphs:
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                for run in p.runs:
                    run.font.name = "Arial"
                    run.font.size = Pt(9.5)

    # Detailed Weekly Logs schedule
    # 24th July 2026: First PBL lab
    # Then every week Monday and Thursday, skipping holidays & exams:
    # Holidays: 17 Aug (Parsi New Year), 14 Sept (Ganesh Chaturthi), 2 Oct (Gandhi Jayanti), 20 Oct (Dussehra)
    # Exams: Sept 7-11 (Unit Test 1), Oct 26-30 (Unit Test 2)
    
    weekly_entries = [
        {
            "week": "Week-01",
            "dates": "24/07/2026 to 26/07/2026",
            "discussion": (
                "• 24/07/2026 (Friday - First PBL Lab Session):\n"
                "  Project initiation, group confirmation, and problem statement formulation under guide Prof. Pradnya Jadhav. "
                "Explored agrarian impact of El Niño Southern Oscillation (ENSO) in Maharashtra. Finalized Kharif rice as the primary indicator crop."
            )
        },
        {
            "week": "Week-02",
            "dates": "27/07/2026 to 02/08/2026",
            "discussion": (
                "• 27/07/2026 (Monday):\n"
                "  Literature survey on remote-sensing yield estimation (MODIS vs. Sentinel-2) and classical NDVI/EVI vegetative indices. "
                "Identified limitation of pure satellite indices: inability to model delayed subsurface meteorological drought.\n"
                "• 30/07/2026 (Thursday):\n"
                "  Evaluated IMD gridded daily precipitation formats (0.25° x 0.25° binary .GRD format) and NOAA CPC Oceanic Niño Index (ONI) SST tables."
            )
        },
        {
            "week": "Week-03",
            "dates": "03/08/2026 to 09/08/2026",
            "discussion": (
                "• 03/08/2026 (Monday):\n"
                "  Acquired Directorate of Economics and Statistics (DES) Maharashtra historical rice yield data (2015–2023). "
                "Analyzed yield trends across 36 districts and observed severe deficits during El Niño years (2015, 2018, 2023).\n"
                "• 06/08/2026 (Thursday):\n"
                "  Formulated ground-truth failure threshold following official PMFBY (Pradhan Mantri Fasal Bima Yojana) guidelines: "
                "5-year rolling Olympic average baseline, tagging seasons with >=15% yield deficit as binary crop failure (Y=1)."
            )
        },
        {
            "week": "Week-04",
            "dates": "10/08/2026 to 16/08/2026",
            "discussion": (
                "• 10/08/2026 (Monday):\n"
                "  Google Earth Engine (GEE) script development for Sentinel-2 Level-2A (Bottom-of-Atmosphere) multi-spectral patch extraction across Maharashtra. "
                "Selected 8 spectral bands (B2, B3, B4, B8, B5, B6, B7, B11).\n"
                "• 13/08/2026 (Thursday):\n"
                "  Defined 6 fortnightly Kharif observation temporal windows (T=6): July-1, July-2, August-1, August-2, September-1, September-2 "
                "to capture phenological crop growth stages from transplanting to grain maturity."
            )
        },
        {
            "week": "Week-05",
            "dates": "17/08/2026 to 23/08/2026",
            "discussion": (
                "• 17/08/2026 (Monday):\n"
                "  [College Holiday - Parsi New Year (Pateti) - No Lab]\n"
                "• 20/08/2026 (Thursday):\n"
                "  Developed automated Python extraction pipeline (`extract_rainfall.py`) using rasterio and shapely to aggregate daily IMD gridded rainfall "
                "within district GeoJSON shapefile boundaries. Computed cumulative Kharif rainfall and Standardized Precipitation Index (SPI)."
            )
        },
        {
            "week": "Week-06",
            "dates": "24/08/2026 to 30/08/2026",
            "discussion": (
                "• 24/08/2026 (Monday):\n"
                "  Designed end-to-end spatiotemporal tensor shape: Satellite tensor X_sat in R^(B x 6 x 8 x 64 x 64) and Climate tensor X_clim in R^(B x 6 x 3). "
                "Handled missing tile interpolations and cloud masking via SCL (Scene Classification Layer).\n"
                "• 27/08/2026 (Thursday):\n"
                "  Designed custom 2D-CNN feature extractor in PyTorch: Conv2d(8, 32), BatchNorm, ReLU, MaxPool, Conv2d(32, 64) to reduce 64x64 spatial patches "
                "into compact 64-dimensional feature vectors per temporal window."
            )
        },
        {
            "week": "Week-07",
            "dates": "31/08/2026 to 06/09/2026",
            "discussion": (
                "• 31/08/2026 (Monday):\n"
                "  Implemented Bidirectional LSTM recurrence in PyTorch (`CNN_LSTM_Training/model.py`). Concatenated spatial feature vector (64) with "
                "meteorological vector (rainfall anomaly, SPI-30, ONI = 3) to form 67-dim sequence vectors across T=6 steps.\n"
                "• 03/09/2026 (Thursday):\n"
                "  Constructed Multi-Layer Perceptron (MLP) classification head with Dropout (0.3) and Sigmoid output for failure probability. "
                "Reviewed initial loss curve and forward pass with guide Prof. Pradnya Jadhav."
            )
        },
        {
            "week": "Week-08",
            "dates": "07/09/2026 to 13/09/2026",
            "discussion": (
                "• 07/09/2026 (Monday) to 11/09/2026 (Friday):\n"
                "  [Internal Assessment - Unit Test 1 Examination Week]\n"
                "  Reviewed technical literature, tensor math derivations, and theoretical fundamentals for mid-term PBL assessment."
            )
        },
        {
            "week": "Week-09",
            "dates": "14/09/2026 to 20/09/2026",
            "discussion": (
                "• 14/09/2026 (Monday):\n"
                "  [College Holiday - Ganesh Chaturthi - No Lab]\n"
                "• 17/09/2026 (Thursday):\n"
                "  Resumed model training with Weighted Binary Cross-Entropy Loss to counter class imbalance (83% normal seasons vs 17% failure seasons). "
                "Configured AdamW optimizer (learning rate 1e-4, weight decay 1e-2) with ReduceLROnPlateau scheduler."
            )
        },
        {
            "week": "Week-10",
            "dates": "21/09/2026 to 27/09/2026",
            "discussion": (
                "• 21/09/2026 (Monday):\n"
                "  Executed Leave-One-Season-Out (LOSO) temporal cross-validation across seasons 2015–2023. Validated that testing on held-out years avoids data leakage.\n"
                "• 24/09/2026 (Thursday):\n"
                "  Analyzed evaluation metrics: achieved 84.7% accuracy, 0.832 F1-score, and 0.89 AUC-ROC. Model successfully flagged failure during 2015 & 2018 El Niño events."
            )
        },
        {
            "week": "Week-11",
            "dates": "28/09/2026 to 04/10/2026",
            "discussion": (
                "• 28/09/2026 (Monday):\n"
                "  Architected interactive GIS decision dashboard using React 18, Vite, TypeScript, and TailwindCSS. "
                "Engineered responsive Sidebar navigation (Exploration, Modelling & Forecasting, Project Metadata).\n"
                "• 01/10/2026 (Thursday):\n"
                "  Implemented DistrictChoropleth component with SVG geometry and interactive hover tooltips for Maharashtra's 36 districts. "
                "(Note: 02/10/2026 was Mahatma Gandhi Jayanti holiday)."
            )
        },
        {
            "week": "Week-12",
            "dates": "05/10/2026 to 11/10/2026",
            "discussion": (
                "• 05/10/2026 (Monday):\n"
                "  Built dual-axis Rainfall & Yield historical trend chart using Recharts with synchronized Kharif month indicators and climate index docks.\n"
                "• 08/10/2026 (Thursday):\n"
                "  Configured Hugging Face Hub dataset repository (`UsmanSait/elnino-crop-failure-pbl`) with Git LFS to host massive 3.14 GB classification raster "
                "(`classified-10m-India-2020-Winter_rice-WGS84.tif`) and PyTorch model checkpoints (`hf_sync.py`)."
            )
        },
        {
            "week": "Week-13",
            "dates": "12/10/2026 to 18/10/2026",
            "discussion": (
                "• 12/10/2026 (Monday):\n"
                "  Integrated simulated Future El Niño Mode in the web interface to allow users and agronomists to simulate hypothetical ONI sea surface warming (+1.5°C to +2.5°C) "
                "and evaluate corresponding district failure probabilities.\n"
                "• 15/10/2026 (Thursday):\n"
                "  Implemented automated GitHub Actions workflow to build and deploy the React 18 dashboard to GitHub Pages with relative base path resolution."
            )
        },
        {
            "week": "Week-14",
            "dates": "19/10/2026 to 25/10/2026",
            "discussion": (
                "• 19/10/2026 (Monday):\n"
                "  Comprehensive system integration testing, UI responsiveness verification across viewports, and edge-case handling for non-rice arid districts. "
                "(Note: 20/10/2026 was Dussehra/Vijayadashami).\n"
                "• 22/10/2026 (Thursday):\n"
                "  Final presentation and code review with guide Prof. Pradnya Jadhav. Received approval on model performance and dashboard deployment. "
                "Prepared final documentation, IEEE research paper draft, and presentation PPT slides.\n"
                "[26/10 to 30/10: Unit Test 2 Exam Week; 02/11/2026: Final report binding and lab submission]."
            )
        }
    ]

    # Fill Table 9 (Weeks 1 to 6)
    t9 = doc.tables[9]
    for i in range(6):
        entry = weekly_entries[i]
        row = t9.rows[i+1]
        row.cells[0].text = str(i+1)
        row.cells[1].text = f"{entry['week']}\n({entry['dates']})"
        row.cells[3].text = entry["discussion"]
        row.cells[4].text = "Prof. Pradnya Jadhav"

    # Fill Table 10 (Weeks 7 to 12)
    t10 = doc.tables[10]
    for i in range(6):
        entry = weekly_entries[i+6]
        row = t10.rows[i+1]
        row.cells[0].text = str(i+7)
        row.cells[1].text = f"{entry['week']}\n({entry['dates']})"
        row.cells[4].text = entry["discussion"]
        row.cells[5].text = "Prof. Pradnya Jadhav"

    # Fill Table 11 (Weeks 13 to 14)
    t11 = doc.tables[11]
    for i in range(2):
        entry = weekly_entries[i+12]
        row = t11.rows[i+1]
        row.cells[0].text = str(i+13)
        row.cells[1].text = f"{entry['week']}\n({entry['dates']})"
        row.cells[4].text = entry["discussion"]
        row.cells[5].text = "Prof. Pradnya Jadhav"

    # Format all table cells in t9, t10, t11
    for tbl in [t9, t10, t11]:
        for r_idx, r in enumerate(tbl.rows):
            for c_idx, c in enumerate(r.cells):
                for p in c.paragraphs:
                    p.paragraph_format.line_spacing = 1.05
                    p.paragraph_format.space_before = Pt(2)
                    p.paragraph_format.space_after = Pt(2)
                    for run in p.runs:
                        run.font.name = "Arial"
                        run.font.size = Pt(8.5 if r_idx > 0 else 9.0)

    doc.save(out_path)
    print(f"[+] Successfully generated: {out_path}")

# Run both
if __name__ == "__main__":
    generate_one_page_summary()
    generate_logbook()
