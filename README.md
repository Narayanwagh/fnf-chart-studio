# FnF Chart Automation Studio (v1.2.3)

**Owner:** Facts & Factors (FnF Research) | **Developed by:** Vipin

An automated market research visualization and report-structuring suite for [fnfresearch.com](https://www.fnfresearch.com/) that ingests Excel workbooks (`.xlsx` / `.xlsm`) containing report URLs and generates standardized **800 × 400 px (< 100 KB)** PNG infographics plus a complete Word TOC/Figures/Tables document per market.

---

## One-Click Installation (Windows PowerShell)

Run this **single command** in PowerShell on any Windows 10/11 PC to install Python (if missing), download the app, install all required libraries + Playwright Chromium, create `Desktop\FNF_IMAGE_AUTO.xlsx`, and place the **FnF Chart Studio** shortcut on your Desktop:

```powershell
irm https://raw.githubusercontent.com/Narayanwagh/fnf-chart-studio/main/install.ps1 | iex
```

*(If a fresh PC blocks script execution, run this version instead:)*
```powershell
Set-ExecutionPolicy Bypass -Scope Process -Force; irm https://raw.githubusercontent.com/Narayanwagh/fnf-chart-studio/main/install.ps1 | iex
```

---

## Features

- **Main Revenue Bar Chart (`[Market Name].png`)**: FnF greenish-teal gradient bars, faint world map watermark, underlined CAGR callout, colored year pills, Facts & Factors logo, and `source : www.fnfresearch.com`.
- **Segment Overview Infographic (`[Market Name]-segment.png`)**: Key players, dynamic segmentation panels, regional analysis, CAGR badge, and vector social media icons.
- **Drivers, Restraints & Opportunities (`[Market Name]-DROs.png`)**: Complete report-extracted sentences dynamically fitted inside rounded panels with vector social media icons.
- **Segment Pie & Doughnut Charts (`[Market Name]-[Segment].png` & `-Doughnut.png`)**: Both Pie and Doughnut options per segment category, automatically assigning the largest share to the report-identified largest subsegment with automatic capitalization & typo cleanup.
- **Geographical Regional Analysis (`[Market Name]-Geography.png`)**: World map highlighting the largest and/or fastest-growing region from the report.
- **Word Document (`[Market Name] - TOC, List of Figures & Tables.docx`)**: Complete Table of Content, List of Figures, and List of Tables dynamically tailored to the report's segments, forecast years, all 6 regions (including Africa), and key players (no page numbers).
- **Optimized Image Size**: All PNGs are exported at **800 × 400 px** and compressed **below 100 KB**.
- **Output Selection Checkboxes**: Choose exactly which outputs to generate (`Main Image`, `Segment Overview`, `DROs`, `Segment Pie & Doughnut`, `Geographical Map`, `Word TOC & Tables`).
- **Persistent Settings**: Configure and save your default Excel directory and default Output directory via **⚙ Settings**.
- **In-App Auto-Updater**: Click **Check for Updates** inside the app to automatically download and apply new releases from GitHub without opening PowerShell.

---

## CLI Usage (Optional)

```powershell
python bulk_market_chart_generator.py --input "C:\Users\Lenovo\Desktop\FNF_IMAGE_AUTO.xlsx"
```
