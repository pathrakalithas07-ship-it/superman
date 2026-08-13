#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Streamlit dashboard for the SmartFan energy savings data.

This script is completely self‑contained.  Save it to a file (e.g. `smartfan_dashboard.py`)
and launch it with:

    streamlit run smartfan_dashboard.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def create_streamlit_dashboard() -> None:
    """
    Build and display the SmartFan energy dashboard.

    The data is embedded directly in the function so that no external files or
    arguments are required.  The layout follows the original design:
        • Title and brief description
        • Four key metrics (total consumption, baseline, energy saved, avg conservation)
        • Three charts (line, bar, scatter)
        • A data table
    """

    # ------------------------------------------------------------------
    # 1.  Data
    # ------------------------------------------------------------------
    data_dict = {
        'project': 'SmartFan',
        'dataset_type': 'mock_energy_data',
        'unit_energy': 'kWh',
        'records': [
            {'date': '2026-08-01', 'consumption_kwh': 2.4,  'baseline_kwh': 3.2, 'energy_saved_kwh': 0.8,  'conservation_percent': 25},
            {'date': '2026-08-02', 'consumption_kwh': 2.15, 'baseline_kwh': 3.2, 'energy_saved_kwh': 1.05, 'conservation_percent': 32.81},
            {'date': '2026-08-03', 'consumption_kwh': 1.95, 'baseline_kwh': 3.2, 'energy_saved_kwh': 1.25, 'conservation_percent': 39.06},
            {'date': '2026-08-04', 'consumption_kwh': 2.7,  'baseline_kwh': 3.5, 'energy_saved_kwh': 0.8,  'conservation_percent': 22.86},
            {'date': '2026-08-05', 'consumption_kwh': 1.8,  'baseline_kwh': 3.2, 'energy_saved_kwh': 1.4,  'conservation_percent': 43.75},
            {'date': '2026-08-06', 'consumption_kwh': 1.65, 'baseline_kwh': 3.0, 'energy_saved_kwh': 1.35, 'conservation_percent': 45},
            {'date': '2026-08-07', 'consumption_kwh': 2.05, 'baseline_kwh': 3.2, 'energy_saved_kwh': 1.15, 'conservation_percent': 35.94},
            {'date': '2026-08-08', 'consumption_kwh': 1.55, 'baseline_kwh': 3.0, 'energy_saved_kwh': 1.45, 'conservation_percent': 48.33},
            {'date': '2026-08-09', 'consumption_kwh': 1.7,  'baseline_kwh': 3.1, 'energy_saved_kwh': 1.4,  'conservation_percent': 45.16},
            {'date': '2026-08-10', 'consumption_kwh': 1.6,  'baseline_kwh': 3.0, 'energy_saved_kwh': 1.4,  'conservation_percent': 46.67}
        ],
        'summary': {
            'total_consumption_kwh': 19.55,
            'total_baseline_kwh': 31.6,
            'total_energy_saved_kwh': 12.05,
            'average_conservation_percent': 38.48
        }
    }

    # Convert to a DataFrame
    df = pd.DataFrame(data_dict['records'])
    df['date'] = pd.to_datetime(df['date'])
    summary = data_dict['summary']

    # ------------------------------------------------------------------
    # 2.  Header
    # ------------------------------------------------------------------
    st.set_page_config(page_title="SmartFan Energy Dashboard", layout="wide")
    st.title("🌀 SmartFan Energy Dashboard")
    st.markdown(
        """
        This dashboard visualises the energy consumption and savings of the **SmartFan** system.
        Data shown below is a mock dataset for the period 2026‑08‑01 to 2026‑08‑10.
        """
    )

    # ------------------------------------------------------------------
    # 3.  Metrics
    # ------------------------------------------------------------------
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        label="Total Consumption",
        value=f"{summary['total_consumption_kwh']:.2f} kWh",
        delta=f"{summary['total_consumption_kwh'] - summary['total_baseline_kwh']:.2f} kWh",
    )
    col2.metric(
        label="Total Baseline",
        value=f"{summary['total_baseline_kwh']:.2f} kWh",
    )
    col3.metric(
        label="Total Energy Saved",
        value=f"{summary['total_energy_saved_kwh']:.2