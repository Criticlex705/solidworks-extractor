"""
SolidWorks Data Visualizer

Creates interactive visualizations from extracted SolidWorks data.
Uses Plotly for interactive charts that work in notebooks and browsers.
"""

import numpy as np
import pandas as pd

try:
    import plotly.graph_objects as go
    import plotly.express as px
    PLOTLY_AVAILABLE = True
except ImportError:
    PLOTLY_AVAILABLE = False


# ──────────────────────────────────────────────
# Mass Properties Visualizations
# ──────────────────────────────────────────────


def plot_mass_properties_radar(data, title="Mass Properties Radar"):
    """
    Create a radar chart of mass properties.

    Parameters
    ----------
    data : dict
        Dictionary with mass, volume, density keys
    title : str
        Chart title
    """
    if not PLOTLY_AVAILABLE:
        print("⚠️  plotly not installed - skipping radar chart")
        return None

    mass = data.get("mass", 0)
    volume = data.get("volume", 0)
    density = data.get("density", 0)

    # Normalize values for radar chart
    max_mass = 100  # kg reference
    max_volume = 10000  # cm³ reference
    max_density = 10  # g/cm³ reference

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=[
            mass / max_mass,
            volume / max_volume,
            density / max_density
        ],
        theta=['Mass (kg)', 'Volume (cm³)', 'Density (g/cm³)'],
        fill='toself',
        name='Mass Properties',
        line_color='royalblue',
        fillcolor='rgba(30, 144, 255, 0.3)',
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 10],
                tickmode='linear',
                tick0=0,
                dtick=0.2
            )
        ),
        title=title,
        showlegend=False,
        width=600,
        height=500,
    )

    fig.show()
    return fig


def plot_principal_moments_bar(data, title="Principal Moments of Inertia"):
    """
    Create a bar chart of principal moments.

    Parameters
    ----------
    data : dict
        Dictionary with principal_moments key
    title : str
        Chart title
    """
    if not PLOTLY_AVAILABLE:
        print("⚠️  plotly not installed - skipping bar chart")
        return None

    moments = data.get("principal_moments", [0, 0, 0])
    labels = ["I_xx", "I_yy", "I_zz"]

    fig = go.Figure(
        data=go.Bar(
            x=labels,
            y=moments,
            marker_color=["#1f77b4", "#ff7f0e", "#2ca02c"],
            text=[f'{m:,.0f}' for m in moments],
            textposition='auto',
        )
    )

    fig.update_layout(
        title=title,
        yaxis_title="kg·mm²",
        showlegend=False,
        width=600,
        height=400,
    )

    fig.show()
    return fig


def plot_mass_breakdown(data, title="Mass Breakdown"):
    """
    Create a pie chart showing mass composition elements.

    Parameters
    ----------
    data : dict
        Dictionary with mass properties
    title : str
        Chart title
    """
    if not PLOTLY_AVAILABLE:
        print("⚠️  plotly not installed - skipping pie chart")
        return None

    # Create illustrative breakdown (volume × density = mass)
    volume = data.get("volume", 1000)
    density = data.get("density", 7.8)

    # Different material contributions (illustrative)
    categories = ['Structural', 'Hardware', 'Coatings', 'Internal']
    values = [
        volume * density * 0.5,
        volume * density * 0.15,
        volume * density * 0.1,
        volume * density * 0.25,
    ]

    fig = go.Figure(data=go.Pie(
        labels=categories,
        values=values,
        hole=0.4,
        marker_colors=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'],
    ))

    fig.update_layout(
        title=title,
        showlegend=True,
        width=500,
        height=400,
    )

    fig.show()
    return fig


# ──────────────────────────────────────────────
# Dimension Visualizations
# ──────────────────────────────────────────────


def plot_dimensions_radar(dimensions, title="Part Dimensions"):
    """
    Create a radar chart of key dimensions.

    Parameters
    ----------
    dimensions : dict
        Dictionary with dimension names and values
    title : str
        Chart title
    """
    if not PLOTLY_AVAILABLE:
        print("⚠️  plotly not installed - skipping radar chart")
        return None

    # Filter out non-numeric keys like 'extraction_method'
    numeric_dims = {k: v for k, v in dimensions.items()
                   if isinstance(v, (int, float))}

    if not numeric_dims:
        print("⚠️  No numeric dimension data to visualize")
        return None

    # Convert values to float (should already be, but just in case)
    categories = list(numeric_dims.keys())
    values = [float(v) for v in numeric_dims.values()]

    # Normalize for better visualization
    max_val = max(values) if values else 1
    normalized = [v / max_val for v in values]

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=normalized,
        theta=categories,
        fill='toself',
        name='Dimensions',
        line_color='green',
        fillcolor='rgba(34, 139, 34, 0.3)',
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1],
                tickmode='linear',
                tick0=0,
                dtick=0.2
            )
        ),
        title=title,
        showlegend=False,
        width=600,
        height=500,
    )

    fig.show()
    return fig


def plot_dimension_bar(dimensions, title="Part Dimensions"):
    """
    Create a bar chart of dimensions.

    Parameters
    ----------
    dimensions : dict
        Dictionary with dimension names and values
    title : str
        Chart title
    """
    if not PLOTLY_AVAILABLE:
        print("⚠️  plotly not installed - skipping bar chart")
        return None

    # Filter to numeric values only
    numeric_dims = {k: v for k, v in dimensions.items()
                   if isinstance(v, (int, float))}

    if not numeric_dims:
        print("⚠️  No numeric dimension data to visualize")
        return None

    fig = go.Figure(data=go.Bar(
        x=list(numeric_dims.keys()),
        y=list(numeric_dims.values()),
        marker_color='green',
        text=list(numeric_dims.values()),
        textposition='auto',
    ))

    fig.update_layout(
        title=title,
        yaxis_title="mm",
        showlegend=False,
        width=600,
        height=400,
        xaxis_tickangle=45,
    )

    fig.show()
    return fig


# ──────────────────────────────────────────────
# Comparative Analysis
# ──────────────────────────────────────────────


def compare_mass_properties(data_list, titles=None, title="Comparison"):
    """
    Compare multiple mass property sets on same radar chart.

    Parameters
    ----------
    data_list : list of dict
        List of mass property dictionaries
    titles : list of str, optional
        Titles for each data set
    title : str
        Overall chart title
    """
    if not PLOTLY_AVAILABLE:
        print("⚠️  plotly not installed - skipping comparison")
        return None

    if titles is None:
        titles = [f"Part {i+1}" for i in range(len(data_list))]

    fig = go.Figure()

    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']

    for i, data in enumerate(data_list):
        mass = data.get("mass", 0)
        volume = data.get("volume", 0)
        density = data.get("density", 0)

        fig.add_trace(go.Scatterpolar(
            r=[mass / 100, volume / 1000, density / 10],
            theta=['Mass (kg)', 'Volume (L)', 'Density (g/cm³)'],
            fill='toself',
            name=titles[i],
            line_color=colors[i % len(colors)],
            fillcolor=rgba_alpha(colors[i % len(colors)], 0.15),
        ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 10],
            )
        ),
        title=title,
        showlegend=True,
        width=700,
        height=500,
    )

    return fig


def rgba_alpha(hex_color, alpha):
    """Convert hex color to rgba with alpha."""
    # Simple mapping for common colors
    color_map = {
        '#1f77b4': 'rgba(31, 119, 180, {})',
        '#ff7f0e': 'rgba(255, 127, 14, {})',
        '#2ca02c': 'rgba(44, 160, 44, {})',
        '#d62728': 'rgba(214, 39, 40, {})',
        '#9467bd': 'rgba(148, 103, 189, {})',
    }
    rgba_template = color_map.get(hex_color, 'rgba(0, 0, 0, {})')
    return rgba_template.format(alpha)


# ──────────────────────────────────────────────
# Export friendly functions
# ────────────────────────────────────────────__

__all__ = [
    'plot_mass_properties_radar',
    'plot_principal_moments_bar',
    'plot_mass_breakdown',
    'plot_dimensions_radar',
    'plot_dimension_bar',
    'compare_mass_properties',
]