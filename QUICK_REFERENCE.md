# SolidWorks Extractor - Quick Reference

## Installation
```bash
pip install -r requirements.txt
cd solidworks-extractor
```

## Core Commands

### List Property Types
```bash
python extract.py --list-props
```
Output: mass_properties, dimensions, custom_properties

### Synthetic Data Mode (no SolidWorks needed)
```bash
python extract.py --synthetic
```
Output: Mass, volume, density, center of mass, principal moments, custom properties

### Real SolidWorks File (when SolidWorks installed)
```bash
python extract.py path/to/part.sldprt
```

### Tolerance Analysis (Python API)
```python
from extract import extract_dimensions, analyze_tolerance_stackup

dims = extract_dimensions(synthetic=True)
ta = analyze_tolerance_stackup(dims)

# Key results:
ta['worst_case_total']    # ±1.700 mm - worst-case summation
ta['rss_tolerance']       # ±0.632 mm - statistical (RSS)
ta['critical_dimensions'] # Top 3 dimensions with highest tolerance %
ta['analysis_notes']      # Human-readable recommendations
```

### Batch Processing (Python API)
```python
from extract import process_batch

files = ["file1.sldprt", "file2.sldprt"]
results = process_batch(files, output_dir="results/")
# Generates: results/batch_extraction_results.csv + .json
```

### Visualizations (Plotly interactive)
```bash
python extract.py --synthetic --visualize
# Or from Python:
from visualize import Visualizer
visualizer = Visualizer(data)
visualizer.plot_mass_properties_radar(...)
visualizer.plot_principal_moments_bar(...)
visualizer.plot_tolerance_analysis(...)
```

## Tolerance Defaults (Used When No SW Installed)
| Dimension | Default Tolerance |
|-----------|------------------|
| hole_diameter | ±0.2 mm |
| wall_thickness | ±0.15 mm |
| fillet_radius | ±0.1 mm |
| length | ±0.5 mm |
| width | ±0.5 mm |
| height | ±0.5 mm |

## Output Files (Batch Mode)
- `batch_extraction_results.csv` - Spreadsheet-ready data
- `batch_extraction_results.json` - Full JSON data
- `batch_progress_N.csv` - Intermediate saves during processing

## CV Talking Points
- "Built SolidWorks API data extractor with Python + Plotly visualization"
- "Implemented tolerance stack-up analysis for DFM (Design for Manufacturability)"
- "Batch processing of multiple CAD files for automation"
- "Interactive visualizations using Plotly for stakeholder reports"

## Extensions Ideas
- Streamlit web app interface
- 3D visualization with Three.js
- Excel direct export
- REST API server
- Integration with actual SolidWorks API (COM/ActiveX)