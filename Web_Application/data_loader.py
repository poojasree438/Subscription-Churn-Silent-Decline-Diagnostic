
from pathlib import Path
import pandas as pd
import streamlit as st

PROJECT_DIR = Path(__file__).resolve().parent.parent

POWER_BI_DATA = (
    PROJECT_DIR
    / "Power bi"
    / "powerbi_dashboard_data.csv"
)

PREDICTION_DATA = (
    Path(__file__).resolve().parent
    / "customer_churn_predictions.csv"
)


@st.cache_data
def load_power_bi_data():
    if not POWER_BI_DATA.exists():
        raise FileNotFoundError(
            f"Power BI dataset not found: {POWER_BI_DATA}"
        )

    return pd.read_csv(
        POWER_BI_DATA,
        low_memory=False
    )


@st.cache_data
def load_predictions():
    if not PREDICTION_DATA.exists():
        raise FileNotFoundError(
            f"Prediction file not found: {PREDICTION_DATA}"
        )

    return pd.read_csv(PREDICTION_DATA)


@st.cache_data
def load_power_bi_preview():
    if not POWER_BI_DATA.exists():
        raise FileNotFoundError(
            f"Power BI dataset not found: {POWER_BI_DATA}"
        )

    return pd.read_csv(
        POWER_BI_DATA,
        nrows=5,
        low_memory=False
    )
