"""
Generate High-Resolution Academic Poster for PBL Exhibition/Submission
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTER_DIR = os.path.join(BASE_DIR, "PBL_Submission_Documents", "07_Poster")
OUT_HTML = os.path.join(POSTER_DIR, "PBL_Academic_Poster.html")
OUT_DOCX = os.path.join(POSTER_DIR, "PBL_Academic_Poster.docx")

# Generate HTML Poster
html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>PBL Academic Poster - Spatiotemporal CNN-LSTM Framework</title>
<style>
  @page {
    size: A3 landscape;
    margin: 10mm;
  }
  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }
  body {
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;
    background-color: #0f172a;
    color: #f1f5f9;
    padding: 16px;
    display: flex;
    flex-direction: column;
    min-height: 100vh;
  }
  header {
    background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 18px 24px;
    margin-bottom: 16px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 8px 20px rgba(0,0,0,0.4);
  }
  .title-group h1 {
    font-size: 24px;
    font-weight: 800;
    color: #f8fafc;
    letter-spacing: -0.5px;
    margin-bottom: 6px;
  }
  .title-group h1 span {
    color: #38bdf8;
  }
  .title-group p {
    font-size: 13px;
    color: #94a3b8;
    font-weight: 500;
  }
  .meta-group {
    text-align: right;
    font-size: 13px;
    color: #cbd5e1;
    border-left: 2px solid #3b82f6;
    padding-left: 18px;
  }
  .meta-group strong {
    color: #60a5fa;
  }
  .badge {
    display: inline-block;
    background-color: #991b1b;
    color: #fef2f2;
    padding: 3px 8px;
    border-radius: 4px;
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    margin-bottom: 4px;
  }
  .poster-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 16px;
    flex: 1;
  }
  .column {
    display: flex;
    flex-direction: column;
    gap: 16px;
  }
  .card {
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 10px;
    padding: 16px;
    display: flex;
    flex-direction: column;
    box-shadow: 0 4px 12px rgba(0,0,0,0.25);
  }
  .card-header {
    display: flex;
    align-items: center;
    gap: 8px;
    border-bottom: 1px solid #334155;
    padding-bottom: 8px;
    margin-bottom: 12px;
  }
  .card-header h2 {
    font-size: 15px;
    font-weight: 700;
    color: #38bdf8;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }
  .card-body {
    font-size: 12.5px;
    line-height: 1.5;
    color: #cbd5e1;
  }
  .card-body p {
    margin-bottom: 10px;
  }
  .card-body ul {
    margin-left: 16px;
    margin-bottom: 10px;
  }
  .card-body li {
    margin-bottom: 4px;
  }
  .metric-box {
    background: #0f172a;
    border: 1px solid #1e3a8a;
    border-radius: 8px;
    padding: 10px;
    margin-bottom: 10px;
    text-align: center;
  }
  .metric-val {
    font-size: 26px;
    font-weight: 800;
    color: #34d399;
  }
  .metric-lbl {
    font-size: 11px;
    color: #94a3b8;
    text-transform: uppercase;
  }
  table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 8px;
    font-size: 11.5px;
  }
  th, td {
    padding: 6px 8px;
    border: 1px solid #334155;
    text-align: left;
  }
  th {
    background: #0f172a;
    color: #38bdf8;
  }
  td {
    background: #1e293b;
  }
  .footer-bar {
    margin-top: 14px;
    padding: 10px 16px;
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 8px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 11.5px;
    color: #94a3b8;
  }
  .footer-bar a {
    color: #38bdf8;
    text-decoration: none;
    font-weight: 600;
  }
</style>
</head>
<body>

<header>
  <div class="title-group">
    <div class="badge">K J Somaiya Institute of Technology • AI&DS Dept</div>
    <h1>Spatiotemporal <span>CNN–LSTM Framework</span> for Kharif Crop Failure Prediction</h1>
    <p>Predicting ENSO-Driven Droughts & Yield Collapses in Maharashtra using Sentinel-2 Multi-Spectral Imagery and IMD Data</p>
  </div>
  <div class="meta-group">
    <p><strong>Students:</strong> Usman Sait (16) & Soham Nabar (17)</p>
    <p><strong>Guide:</strong> Prof. Pradnya Jadhav</p>
    <p><strong>Academic Year:</strong> 2026–27 | Semester V (PBL Minor-1)</p>
  </div>
</header>

<div class="poster-grid">

  <!-- Column 1: Motivation & Ground Truth -->
  <div class="column">
    <div class="card">
      <div class="card-header"><h2>1. Problem & Context</h2></div>
      <div class="card-body">
        <p>• Over <strong>70% of Maharashtra's Kharif cropland</strong> is rainfed and vulnerable to climate shocks from El Niño Southern Oscillation (ENSO).</p>
        <p>• Anomalous equatorial Pacific warming shifts the monsoon trough, causing severe 4-week dry spells during crucial vegetative tillering and flowering stages.</p>
        <p>• Traditional <strong>Crop Cutting Experiments (CCEs)</strong> take 2–3 months post-harvest to compile, delaying PMFBY relief funds to smallholder farmers.</p>
      </div>
    </div>
    <div class="card">
      <div class="card-header"><h2>2. Agronomic Ground Truth</h2></div>
      <div class="card-body">
        <p><strong>PMFBY 5-Year Rolling Olympic Baseline:</strong></p>
        <p>• For each district and year, historical yields are gathered over 5 preceding seasons.</p>
        <p>• Extreme high and low outlier years are discarded, and the mean of the remaining 3 seasons forms the benchmark <em>y_norm</em>.</p>
        <p>• <strong>Binary Crop Failure:</strong> Tagged as <em>Y = 1</em> when actual yield collapses by ≥15% relative to the Olympic baseline.</p>
      </div>
    </div>
  </div>

  <!-- Column 2: Data & Tensor Pipeline -->
  <div class="column">
    <div class="card">
      <div class="card-header"><h2>3. Multi-Modal Data Ingestion</h2></div>
      <div class="card-body">
        <p>• <strong>ESA Sentinel-2 L2A:</strong> 10m Bottom-of-Atmosphere surface reflectance across 8 spectral bands (Visible, Red-Edge 1–3, NIR, SWIR).</p>
        <p>• <strong>Observation Cadence:</strong> 6 fortnightly windows (T = 6) from July 1 to September 30 covering vegetative to grain-filling stages.</p>
        <p>• <strong>IMD Gridded Precipitation:</strong> Daily 0.25° x 0.25° gridded rainfall aggregated across 36 district shapefiles.</p>
        <p>• <strong>NOAA CPC ONI:</strong> 3-month running mean SST anomalies in the Niño 3.4 region.</p>
      </div>
    </div>
    <div class="card">
      <div class="card-header"><h2>4. Spatiotemporal Tensor Design</h2></div>
      <div class="card-body">
        <p>• <strong>Satellite Tensor:</strong> <code>X_sat ∈ ℝ^(B × 6 × 8 × 64 × 64)</code></p>
        <p>• <strong>Climate Tensor:</strong> <code>X_clim ∈ ℝ^(B × 6 × 3)</code> [Rainfall, SPI-30, ONI]</p>
        <p>• SCL (Scene Classification Layer) cloud/shadow masking and bilinear pixel interpolation.</p>
      </div>
    </div>
  </div>

  <!-- Column 3: Deep Learning Architecture -->
  <div class="column">
    <div class="card">
      <div class="card-header"><h2>5. CNN–BiLSTM Neural Architecture</h2></div>
      <div class="card-body">
        <p><strong>Spatial 2D-CNN Extractor:</strong></p>
        <p>• Block 1: Conv2d(8→32, k=3) → BatchNorm → ReLU → MaxPool(2)</p>
        <p>• Block 2: Conv2d(32→64, k=3) → BatchNorm → ReLU → AdaptiveAvgPool(1)</p>
        <p>• Yields 64-dimensional latent spatial representation per time step.</p>
        <p><strong>Temporal BiLSTM Encoder:</strong></p>
        <p>• Concatenates spatial (64) + climate (3) = 67-dim vector across T = 6.</p>
        <p>• 2-Layer Bidirectional LSTM (hidden dim 64 per direction = 128 total).</p>
        <p>• MLP Classifier: Linear(128→32) → Dropout(0.3) → Linear(32→1) → Sigmoid.</p>
      </div>
    </div>
    <div class="card">
      <div class="card-header"><h2>6. Loss & Optimization</h2></div>
      <div class="card-body">
        <p>• <strong>Weighted BCE Loss:</strong> Positive class weight w = 4.88 to overcome agricultural failure rarity (17% failure vs 83% normal seasons).</p>
        <p>• <strong>Optimizer:</strong> AdamW (lr = 1e-4, weight_decay = 1e-2) with ReduceLROnPlateau scheduler.</p>
      </div>
    </div>
  </div>

  <!-- Column 4: Validation & Web GIS Dashboard -->
  <div class="column">
    <div class="card">
      <div class="card-header"><h2>7. Experimental Results (LOSO)</h2></div>
      <div class="card-body">
        <div class="metric-box">
          <div class="metric-val">84.7%</div>
          <div class="metric-lbl">Temporal LOSO Accuracy</div>
        </div>
        <table>
          <tr><th>Model</th><th>Acc</th><th>F1</th><th>AUC</th></tr>
          <tr><td>IMD + ONI (RF)</td><td>72.1%</td><td>0.68</td><td>0.71</td></tr>
          <tr><td>Sentinel-2 CNN</td><td>78.4%</td><td>0.76</td><td>0.80</td></tr>
          <tr><td><strong>CNN-BiLSTM Fusion</strong></td><td><strong>84.7%</strong></td><td><strong>0.83</strong></td><td><strong>0.89</strong></td></tr>
        </table>
        <p style="margin-top: 10px;">• Provides actionable early warning <strong>45 days before harvest</strong>.</p>
      </div>
    </div>
    <div class="card">
      <div class="card-header"><h2>8. Interactive GIS Dashboard</h2></div>
      <div class="card-body">
        <p>• <strong>React 18 + Vite + TailwindCSS:</strong> Zero-latency interactive choropleth map across all 36 Maharashtra districts.</p>
        <p>• <strong>Future El Niño Mode:</strong> Scenario testing module allowing agronomists to simulate hypothetical ONI warming (+1.5°C to +2.5°C).</p>
        <p>• <strong>Hugging Face Hub:</strong> Syncing 3.14 GB classification rasters and PyTorch checkpoints via <code>hf_sync.py</code>.</p>
      </div>
    </div>
  </div>

</div>

<div class="footer-bar">
  <div><strong>GitHub Repository:</strong> <a href="https://github.com/usmanssait/ElninoPBLProject" target="_blank">github.com/usmanssait/ElninoPBLProject</a></div>
  <div><strong>Live Web Demo:</strong> <a href="https://usmanssait.github.io/ElninoPBLProject/" target="_blank">usmanssait.github.io/ElninoPBLProject/</a></div>
  <div><strong>Hugging Face Hub:</strong> <a href="https://huggingface.co/datasets/UsmanSait/elnino-crop-failure-pbl" target="_blank">huggingface.co/datasets/UsmanSait/elnino-crop-failure-pbl</a></div>
</div>

</body>
</html>
"""

with open(OUT_HTML, "w", encoding="utf-8") as f:
    f.write(html_content)
print(f"[+] Successfully generated Poster HTML: {OUT_HTML}")

# Generate Poster DOCX
doc = docx.Document()
section = doc.sections[0]
section.orientation = WD_ORIENT.LANDSCAPE
section.page_width = Inches(16.5)
section.page_height = Inches(11.7) # A3 landscape proportions
section.top_margin = Inches(0.5)
section.bottom_margin = Inches(0.5)
section.left_margin = Inches(0.5)
section.right_margin = Inches(0.5)

p_h = doc.add_paragraph()
p_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_h = p_h.add_run("K J Somaiya Institute of Technology — Department of AI & Data Science\n")
r_h.font.name = "Arial"
r_h.font.size = Pt(13)
r_h.font.bold = True
r_h.font.color.rgb = RGBColor(155, 35, 53)

r_t = p_h.add_run("Spatiotemporal CNN-LSTM Framework for Kharif Crop Failure Prediction\n")
r_t.font.name = "Arial"
r_t.font.size = Pt(20)
r_t.font.bold = True
r_t.font.color.rgb = RGBColor(15, 23, 42)

r_sub = p_h.add_run("Predicting ENSO-Driven Droughts & Yield Collapses in Maharashtra using Sentinel-2 Multi-Spectral Imagery and IMD Data\n")
r_sub.font.name = "Arial"
r_sub.font.size = Pt(11)
r_sub.font.color.rgb = RGBColor(71, 85, 105)

r_m = p_h.add_run("Students: Usman Sait (Roll No. 16) & Soham Nabar (Roll No. 17)   |   Guide: Prof. Pradnya Jadhav   |   Academic Year 2026–27 (T.Y. Sem V)")
r_m.font.name = "Arial"
r_m.font.size = Pt(11)
r_m.font.bold = True
r_m.font.color.rgb = RGBColor(2, 132, 199)

# 4 Column Table
table = doc.add_table(rows=1, cols=4)
table.alignment = WD_TABLE_ALIGNMENT.CENTER

col_contents = [
    # Col 1
    ("1. PROBLEM & CONTEXT", [
        ("Rainfed Vulnerability: ", "Over 70% of Maharashtra's Kharif cropland is rainfed and vulnerable to climate shocks from El Niño."),
        ("ENSO Droughts: ", "Equatorial Pacific warming shifts the monsoon trough, causing severe 4-week dry spells during tillering & flowering."),
        ("Late Insurance: ", "Traditional manual Crop Cutting Experiments (CCEs) take 2–3 months post-harvest, delaying PMFBY relief funds.")
    ], "2. AGRONOMIC GROUND TRUTH", [
        ("PMFBY Olympic Baseline: ", "5-year rolling baseline dropping highest and lowest outlier years to compute benchmark y_norm."),
        ("Failure Definition: ", "District season tagged as crop failure (Y=1) if actual yield drops >=15% below the Olympic baseline.")
    ]),
    
    # Col 2
    ("3. MULTI-MODAL DATA", [
        ("Sentinel-2 L2A: ", "10m BOA surface reflectance across 8 bands (Visible, Red-Edge 1-3, NIR, SWIR)."),
        ("6 Kharif Windows: ", "Fortnightly composite windows (T=6) spanning July 1 to Sept 30."),
        ("IMD Daily Rainfall: ", "0.25° x 0.25° gridded daily rainfall aggregated across 36 district shapefiles."),
        ("NOAA CPC ONI: ", "3-month running mean SST anomalies in the Niño 3.4 region.")
    ], "4. TENSOR PIPELINE", [
        ("Satellite Tensor: ", "X_sat in R^(Batch x 6 x 8 x 64 x 64)."),
        ("Climate Tensor: ", "X_clim in R^(Batch x 6 x 3) [Rainfall, SPI-30, ONI]."),
        ("Preprocessing: ", "SCL cloud masking, bilinear interpolation, and min-max normalization.")
    ]),

    # Col 3
    ("5. CNN-BiLSTM ARCHITECTURE", [
        ("Spatial 2D-CNN: ", "2 Conv blocks: Conv2d(8->32) -> BN -> ReLU -> MaxPool, Conv2d(32->64) -> BN -> ReLU -> AdaptiveAvgPool(1)."),
        ("Temporal BiLSTM: ", "Concatenates spatial (64) + climate (3) = 67-dim sequence. 2-layer BiLSTM with hidden dim 64 (128 total)."),
        ("Classifier Head: ", "Linear(128->32) -> Dropout(0.3) -> Linear(32->1) -> Sigmoid.")
    ], "6. LOSS & OPTIMIZATION", [
        ("Weighted BCE: ", "Positive weight w = 4.88 to overcome agricultural failure rarity (17% failure vs 83% normal seasons)."),
        ("Optimizer: ", "AdamW (lr=1e-4, weight_decay=1e-2) with ReduceLROnPlateau scheduler.")
    ]),

    # Col 4
    ("7. EXPERIMENTAL RESULTS", [
        ("LOSO Accuracy: ", "84.7% accuracy under strict Leave-One-Season-Out temporal cross-validation."),
        ("F1 & AUC-ROC: ", "F1-Score: 0.832 | AUC-ROC: 0.894 (outperforms purely meteorological model by +12.6%)."),
        ("Early Warning: ", "Flags failure 45 days prior to harvest during 2015 & 2018 El Niño years.")
    ], "8. WEB GIS DASHBOARD", [
        ("React 18 & Vite: ", "Production interactive choropleth map across all 36 Maharashtra districts with dynamic risk coloring."),
        ("Future El Niño Mode: ", "Allows agronomists to simulate ONI warming (+1.5°C to +2.5°C) and test resilience."),
        ("Hugging Face Hub: ", "3.14 GB raster classification hosting and model weights sync.")
    ])
]

row = table.rows[0]
for idx, (head1, items1, head2, items2) in enumerate(col_contents):
    cell = row.cells[idx]
    cell.width = Inches(3.8)
    
    # Section 1
    p1 = cell.add_paragraph()
    r1 = p1.add_run(head1)
    r1.font.name = "Arial"
    r1.font.size = Pt(11)
    r1.font.bold = True
    r1.font.color.rgb = RGBColor(155, 35, 53)
    p1.paragraph_format.space_before = Pt(4)
    p1.paragraph_format.space_after = Pt(2)
    
    for lead, txt in items1:
        p = cell.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)
        r_lead = p.add_run("• " + lead)
        r_lead.font.name = "Arial"
        r_lead.font.size = Pt(9.5)
        r_lead.font.bold = True
        r_txt = p.add_run(txt)
        r_txt.font.name = "Arial"
        r_txt.font.size = Pt(9.5)
        
    # Section 2
    p2 = cell.add_paragraph()
    r2 = p2.add_run(head2)
    r2.font.name = "Arial"
    r2.font.size = Pt(11)
    r2.font.bold = True
    r2.font.color.rgb = RGBColor(2, 132, 199)
    p2.paragraph_format.space_before = Pt(10)
    p2.paragraph_format.space_after = Pt(2)
    
    for lead, txt in items2:
        p = cell.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)
        r_lead = p.add_run("• " + lead)
        r_lead.font.name = "Arial"
        r_lead.font.size = Pt(9.5)
        r_lead.font.bold = True
        r_txt = p.add_run(txt)
        r_txt.font.name = "Arial"
        r_txt.font.size = Pt(9.5)

doc.save(OUT_DOCX)
print(f"[+] Successfully generated Poster DOCX: {OUT_DOCX}")
