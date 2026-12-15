# SolidWorks Data Extractor & Visualizer

A Python tool that extracts data from SolidWorks part files and creates interactive visualizations for engineering analysis.

## 🎯 Goal

Automate the extraction of geometric parameters, mass properties, and custom properties from SolidWorks parts/assemblies, and generate comparative visualizations for design optimization and tolerance analysis.

## ⚙️ How it works

1. **Connect** to a SolidWorks part file (.sldprt, .sldasm)
2. **Extract** mass properties, dimensions, material, and custom properties
3. **Visualize** the data using interactive charts
4. **Analyze** tolerance stacking and design trade-offs

## 🛠️ Tech Stack

- Python 3.9+
- `solidworks` COM interface (requires SolidWorks installed)
- `pandas` - data manipulation
- `plotly` - interactive charts
- `numpy` - numerical computing

## 📦 Installation

### Option 1: With SolidWorks installed (full features)

```bash
# 1. Clone the repo
git clone https://github.com/your-username/solidworks-extractor.git
cd solidworks-extractor

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the extractor
python extract.py your_part.sldprt
```

### Option 2: Without SolidWorks (synthetic data mode)

```bash
git clone https://github.com/your-username/solidworks-extractor.git
cd solidworks-extractor
pip install -r requirements.txt
python extract.py --synthetic
```

## 🚀 Quick Start

### With SolidWorks:

```python
from extract import SolidWorksExtractor

extractor = SolidWorksExtractor()
extractor.connect()
data = extractor.extract_mass_properties()
visualizer = Visualizer(data)
visualizer.plot_all()
```

### Without SolidWorks (generates sample data):

```python
from extract import SolidWorksExtractor

extractor = SolidWorksExtractor(synthetic=True)
data = extractor.extract_mass_properties()
visualizer = Visualizer(data)
visualizer.plot_all()
```

## 📊 Output Examples

### Mass Properties Chart

![Mass Properties](docs/mass_properties_chart.png)

*Shows weight, volume, center of mass, and principal moments of inertia*

### Tolerance Stacking Analysis

![Tolerance Stacking](docs/tolerance_stacking.png)

*Visualizes how dimension tolerances accumulate across a assembly*

## 📁 Project Structure

```
solidworks-extractor/
├── extract.py              ← SolidWorks API integration
├── visualize.py            ← Data processing + interactive charts
├── test_data/              ← Sample files + synthetic data generator
│   ├── sample_part.sldprt  ← Placeholder (actual SW needed for real data)
│   └── synthetic_data.json ← Generated sample data
├── docs/                   ← Documentation and examples
│   └── usage_guide.md
├── requirements.txt
└── README.md
```

## 👤 Author

Your Name — [your GitHub](https://github.com/your-username)

## 📜 License

MIT — free to use and modify for personal/educational projects.