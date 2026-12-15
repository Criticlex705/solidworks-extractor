# SolidWorks Extractor Demo Script

## Scenes for Demo Video (5 Minutes)

### Scene 1: Installation & Launch (0:00-0:10)
**Command:** `pip install -r requirements.txt`
**Command:** `cd solidworks-extractor`
**Visual:** Show terminal showing pip install, then changing directory

---

### Scene 2: List Properties (0:10-0:20)
**Command:** `python extract.py --list-props`
**Expected Output:**
```
📋 Available Property Types:
  • mass_properties: mass, volume, density, center_of_mass,
    principal_moments_of_inertia
  • dimensions: length, width, height, hole_diameter,
    wall_thickness, fillet_radius
  • custom_properties: material, finish, tolerance_system,
    designer, project
```
**Visual:** Terminal output screenshot

---

### Scene 3: Synthetic Data Mode (0:20-0:40)
**Command:** `python extract.py --synthetic`
**Expected Output:**
```
🔧 SolidWorks Data Extractor & Analyzer

📥 Extracting data...
   (Synthetic mode - no SolidWorks required)

📊 Extraction Summary
  Mass:         1188.44 kg
  Volume:      998.83 cm³
  Density:     1.19 g/cm³
  Center of Mass: (27.97,9.69,-5.42) mm
  Principal Moments: [83.92, 98.29, 93.27]
  Extraction Method: synthetic

  Custom Properties:
    • material_property: Plastic
    • finish_property: Painted
    • tolerance_system_property: Custom
    • designer_property: Engineering Team
    • project_property: Bracket Design
```
**Visual:** Terminal output with extraction summary

---

### Scene 4: Tolerance Analysis (0:40-1:10)
**Python Code:**
```python
from extract import extract_dimensions, analyze_tolerance_stackup

dims = extract_dimensions(synthetic=True)
ta = analyze_tolerance_stackup(dims)

print(f"Worst-case total: ±{ta['worst_case_total']:.3f} mm")
print(f"RSS statistical: ±{ta['rss_tolerance']:.3f} mm")
print(f"Critical dims: {ta['critical_dimensions'][0][0]} ({ta['critical_dimensions'][0][1]}%), "
      f"{ta['critical_dimensions'][1][0]} ({ta['critical_dimensions'][1][1]}%)")
print(f"Notes: {ta['analysis_notes'][0]}")
```

**Expected Output:**
```
Worst-case total: ±1.700 mm
RSS statistical: ±0.632 mm
Critical dims: hole_diameter (12.50%), wall_thickness (8.20%)
Notes: ⚠️  hole_diameter has 12.50% tolerance - consider redesign
       • Features with high tolerance (±0.3 mm): hole_diameter
       • Total worst-case stack-up: ±1.70 mm - may affect assembly fit
```
**Visual:** Python code + output terminal screenshot

**Narration:** "This is the advanced tolerance analysis feature. It calculates how manufacturing tolerances accumulate across multiple dimensions. The worst-case method sums all tolerances, while RSS gives a statistical prediction. I also identify critical dimensions and provide actionable recommendations for redesign or manufacturing control."

---

### Scene 5: Batch Processing (1:10-1:30)
**Command:** `python extract.py --batch file1.sldprt file2.sldprt --batch-out results/`
**Expected Output:**
```
📦 Batch processing 2 files...

[1/2] Processing: file1.sldprt
[2/2] Processing: file2.sldprt

✅ Batch complete: 2 files processed

💾 Batch results saved:
  • results/batch_extraction_results.csv
  • results/batch_extraction_results.json
```

**Visual:** Terminal showing batch processing + file output

**Narration:** "For production use, I can process multiple files at once. The batch mode extracts from each file, runs tolerance analysis, and saves comprehensive CSV and JSON reports. This is perfect for analyzing entire design packages."

---

### Scene 6: CV & Interview Talking Points (1:30-1:45)
**On Resume:**
```
SolidWorks Data Extractor & Analyzer
- Python tool for automating SolidWorks data extraction
- Implemented tolerance stack-up analysis for DFM
- Batch processing of multiple CAD files
- Interactive Plotly visualizations for reporting
```

**In Interview:**
> "My project has two major features. First, tolerance analysis - I implemented worst-case and RSS tolerance stack-up analysis. This calculates how manufacturing tolerances accumulate, identifies critical dimensions, and gives recommendations. It's valuable for DFM analysis and predicting assembly fit.

> Second, batch processing - I can process any number of SolidWorks files at once, extracting all properties from each one and generating comprehensive reports. Both features demonstrate that I can handle complex engineering calculations and build tools that save time."

**Visual:** Resume bullet points + interview soundbite visual

---

### Scene 7: GitHub & Next Steps (1:45-2:00)
**Visual:** GitHub repository page
**Commands:**
```bash
github.com/new  → name: solidworks-extractor → Public
git init
git add .
git commit -m "Initial commit"
git remote add origin git@github.com:your-username/solidworks-extractor.git
git push -u origin main
```

**Narration:** "I can push this to GitHub as a public repository. Future extensions could include: Streamlit web app interface, 3D visualization with Three.js, Excel export, or REST API. This project demonstrates Python CAD integration, manufacturing analysis, and tool building - perfect for showing employers."

**Visual:** GitHub repo homepage with file tree