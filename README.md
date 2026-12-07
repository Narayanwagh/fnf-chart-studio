# FnF Chart Automation Studio (v1.1.1)

**Owner:** Facts & Factors (FnF Research) | **Developed by:** Vipin

An automated Python-based market research visualization system for [fnfresearch.com](https://www.fnfresearch.com/) that ingests Excel workbooks (`.xlsx` or `.xlsm`) containing report URLs, extracts market metrics, segmentation, and dynamics, and generates **three 300 DPI PNG images** per market:

1. **Market Revenue Bar Chart** (`[Market Name].png`)
2. **Market Segmentation Infographic** (`[Market Name]-segment.png`)
3. **Drivers, Restraints & Opportunities (DRO) Infographic** (`[Market Name]-DROs.png`)

All three images are saved inside an isolated directory named after each market (`Market_Charts/<Market Name>/`).

---

## Quick Start

### Option 1: Portable EXE (No Python Required)
1. Extract `FnF_Chart_Studio_Portable.zip`.
2. Double-click `Create_Desktop_Shortcut.bat` to place **FnF Chart Studio** on your Desktop.
3. Save your Excel workbook on your Desktop as `FNF_IMAGE_AUTO.xlsx` (or `.xlsm`).
4. Double-click **FnF Chart Studio** on your Desktop and click **START 3-PNG GENERATION**.

### Option 2: Run from Source / PowerShell
```powershell
pip install -r requirements.txt
python -m playwright install chromium
python bulk_market_chart_generator.py --gui
```

Or via CLI:
```powershell
python bulk_market_chart_generator.py --input "C:\Users\Lenovo\Desktop\FNF_IMAGE_AUTO.xlsx"
```
