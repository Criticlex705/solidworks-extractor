"""
Demo Visuals Generator for SolidWorks Extractor

This script generates all the screenshots/charts needed for a demo video.
Run this to create visual content for your project demonstration.
"""

import sys
import os
sys.path.insert(0, '/sessions/busy-admiring-faradayaf976e/mnt/outputs/solidworks-extractor')

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# ──────────────────────────────────────────────
# Generate Synthetic Data
# ──────────────────────────────────────────────

np.random.seed(42)

# Mass properties
mass = round(np.random.uniform(500, 2000), 2)  # grams → convert later
volume = round(np.random.uniform(1000, 5000), 2)
density = round(np.random.uniform(2.5, 8.0), 2)
com = [float(np.random.uniform(-20, 20)) for _ in range(3)]
principal_moments = [
    round(100 * (volume / 1000) ** (2/3) + np.random.uniform(-30, 30), 2)
    for _ in range(3)
]

dimensions = {
    "length": round(float(np.random.uniform(50, 200)), 2),
    "width": round(float(np.random.uniform(30, 150)), 2),
    "height": round(float(np.random.uniform(20, 100)), 2),
    "hole_diameter": round(float(np.random.uniform(5, 20)), 2),
    "wall_thickness": round(float(np.random.uniform(2, 10)), 2),
    "fillet_radius": round(float(np.random.uniform(1, 5)), 2),
}

custom_props = {
    "material_property": np.random.choice(["Steel", "Aluminum", "Titanium", "Plastic"]),
    "finish_property": np.random.choice(["Painted", "Anodized", "Zinc-plated"]),
    "tolerance_system_property": np.random.choice(["ISO 2768", "ASME Y14.5", "Custom"]),
    "designer_property": np.random.choice(["John Doe", "Jane Smith", "Engineering Team"]),
    "project_property": np.random.choice(["Bracket Design", "Housing Assembly", "Shaft Component"]),
}

# ──────────────────────────────────────────────
# Generate Visual 1: Mass Properties Radar
# ──────────────────────────────────────────────

def generate_mass_radar():
    """Generate radar chart of mass properties."""
    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=[mass / 100, volume / 100, density / 2],
        theta=['Mass (kg)', 'Volume (L)', 'Density (g/cm³)'],
        fill='toself',
        name='Mass Properties',
        line_color='royalblue',
        fillcolor='rgba(30, 144, 255, 0.3)',
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 10])
        ),
        title="Mass Properties Radar Chart",
        showlegend=False,
        width=600,
        height=500,
    )

    return fig

# ──────────────────────────────────────────────
# Generate Visual 2: Principal Moments Bar
# ──────────────────────────────────────────────

def generate_principal_moments_bar():
    """Generate bar chart of principal moments."""
    labels = ["I_xx", "I_yy", "I_zz"]
    colors = ["#1f77b4", "#ff7f0e", "#2ca02c"]

    fig = go.Figure(data=go.Bar(
        x=labels,
        y=principal_moments,
        marker_color=colors,
        text=[f'{m:,.0f}' for m in principal_moments],
        textposition='auto',
    ))

    fig.update_layout(
        title="Principal Moments of Inertia",
        yaxis_title="kg·mm²",
        showlegend=False,
        width=600,
        height=400,
    )

    return fig

# ──────────────────────────────────────────────
# Generate Visual 3: Tolerance Analysis Bar
# ──────────────────────────────────────────────

def generate_tolerance_bar():
    """Generate tolerance analysis bar chart."""
    tolerance_defaults = {
        "hole_diameter": 0.2,
        "wall_thickness": 0.15,
        "fillet_radius": 0.1,
        "length": 0.5,
        "width": 0.5,
        "height": 0.5,
    }

    # Calculate tolerance ratios
    ratios = {}
    for dim, tol in tolerance_defaults.items():
        val = dimensions.get(dim, 0)
        ratios[dim] = round((tol / val) * 100, 1) if val > 0 else 0

    # Sort by ratio
    sorted_dims = sorted(ratios.items(), key=lambda x: x[1], reverse=True)

    fig = go.Figure(data=go.Bar(
        x=[d for d, r in sorted_dims],
        y=[r for d, r in sorted_dims],
        marker_color=['#d62728' if r > 10 else '#ff7f0e' if r > 5 else '#2ca02c' for d, r in sorted_dims],
        text=[f'{r}%' for d, r in sorted_dims],
        textposition='auto',
    ))

    fig.update_layout(
        title="Tolerance Stack-up Analysis",
        yaxis_title="Tolerance (% of nominal)",
        showlegend=False,
        width=600,
        height=400,
        xaxis_tickangle=45,
    )

    return fig, ratios, sorted_dims

# ──────────────────────────────────────────────
# Generate Visual 4: Dimensions Bar
# ──────────────────────────────────────────────

def generate_dimensions_bar():
    """Generate dimensions bar chart."""
    fig = go.Figure(data=go.Bar(
        x=list(dimensions.keys()),
        y=list(dimensions.values()),
        marker_color='green',
        text=list(dimensions.values()),
        textposition='auto',
    ))

    fig.update_layout(
        title="Part Dimensions",
        yaxis_title="mm",
        showlegend=False,
        width=600,
        height=400,
        xaxis_tickangle=45,
    )

    return fig

# ──────────────────────────────────────────────
# Generate Visual 5: Custom Properties Pie
# ──────────────────────────────────────────────

def generate_custom_pie():
    """Generate custom properties pie chart."""
    categories = list(custom_props.keys())
    values = list(custom_props.values())

    fig = go.Figure(data=go.Pie(
        labels=categories,
        values=[1] * len(categories),  # Equal slices for demo
        hole=0.4,
    ))

    fig.update_layout(
        title="Custom Properties",
        showlegend=True,
        width=500,
        height=400,
    )

    return fig

# ──────────────────────────────────────────────
# Generate Analysis Text
# ──────────────────────────────────────────────

def generate_analysis_text():
    """Generate tolerance analysis text for demo."""
    tolerance_defaults = {
        "hole_diameter": 0.2,
        "wall_thickness": 0.15,
        "fillet_radius": 0.1,
        "length": 0.5,
        "width": 0.5,
        "height": 0.5,
    }

    ratios = {}
    for dim, tol in tolerance_defaults.items():
        val = dimensions.get(dim, 0)
        ratios[dim] = round((tol / val) * 100, 1) if val > 0 else 0

    sorted_dims = sorted(ratios.items(), key=lambda x: x[1], reverse=True)

    worst_case = sum(tolerance_defaults.values())
    import math
    rss = math.sqrt(sum(t**2 for t in tolerance_defaults.values()))

    notes = []
    if sorted_dims and sorted_dims[0][1] > 10:
        notes.append(f"⚠️  {sorted_dims[0][0]} has {sorted_dims[0][1]}% tolerance - consider redesign")

    high_tol = [dim for dim, tol in tolerance_defaults.items() if tol > 0.3]
    if high_tol:
        notes.append(f"• Features with high tolerance: {', '.join(high_tol)}")

    if worst_case > 1.0:
        notes.append(f"• Total worst-case stack-up: ±{worst_case:.2f} mm - may affect assembly fit")
    else:
        notes.append(f"• Total worst-case stack-up: ±{worst_case:.2f} mm - acceptable for most assemblies")

    return {
        "ratios": ratios,
        "sorted_dims": sorted_dims,
        "worst_case": worst_case,
        "rss": rss,
        "notes": notes
    }

# ──────────────────────────────────────────────
# Save All Visuals as HTML (renderable in browser)
# ──────────────────────────────────────────────

def save_visual_html():
    """Save all visualizations as HTML files for the demo."""

    os.makedirs("demo_output", exist_ok=True)

    # Visual 1: Mass Properties Radar
    fig1 = generate_mass_radar()
    fig1.write_html("demo_output/mass_radar.html", include_plotlyjs="cdn")
    print("✅ Saved: demo_output/mass_radar.html")

    # Visual 2: Principal Moments Bar
    fig2 = generate_principal_moments_bar()
    fig2.write_html("demo_output/principal_moments.html", include_plotlyjs="cdn")
    print("✅ Saved: demo_output/principal_moments.html")

    # Visual 3: Tolerance Bar
    fig3, ratios, sorted_dims = generate_tolerance_bar()
    fig3.write_html("demo_output/tolerance_analysis.html", include_plotlyjs="cdn")
    print("✅ Saved: demo_output/tolerance_analysis.html")

    # Visual 4: Dimensions Bar
    fig4 = generate_dimensions_bar()
    fig4.write_html("demo_output/dimensions.html", include_plotlyjs="cdn")
    print("✅ Saved: demo_output/dimensions.html")

    # Visual 5: Custom Properties Pie
    fig5 = generate_custom_pie()
    fig5.write_html("demo_output/custom_props.html", include_plotlyjs="cdn")
    print("✅ Saved: demo_output/custom_props.html")

    # Analysis text
    analysis = generate_analysis_text()
    with open("demo_output/analysis_text.txt", "w") as f:
        f.write("=" * 60 + "\n")
        f.write("TOLERANCE ANALYSIS RESULTS\n")
        f.write("=" * 60 + "\n\n")

        f.write("Dimension Tolerance Ratios (% of nominal):\n")
        for dim, ratio in analysis["ratios"].items():
            f.write(f"  {dim:15s}: {ratio:6.1f}%\n")

        f.write(f"\nWorst-case total tolerance: ±{analysis['worst_case']:.3f} mm\n")
        f.write(f"RSS (statistical) tolerance: ±{analysis['rss']:.3f} mm\n\n")

        f.write("Critical Dimensions (top 3):\n")
        for dim, percent in analysis["sorted_dims"][:3]:
            f.write(f"  {dim:15s}: {percent:6.1f}%\n")

        f.write("\nRecommendations:\n")
        for note in analysis["notes"]:
            f.write(f"  {note}\n")

    print("✅ Saved: demo_output/analysis_text.txt")

    print("\n" + "=" * 60)
    print("All demo visuals saved to demo_output/ folder")
    print("=" * 60)


if __name__ == "__main__":
    save_visual_html()