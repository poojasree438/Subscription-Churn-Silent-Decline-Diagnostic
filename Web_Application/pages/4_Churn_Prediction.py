
import streamlit as st
import pandas as pd
from pathlib import Path
import plotly.express as px

st.set_page_config(
    page_title="Churn Prediction",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #F0F7F2;
}
[data-testid="stMetric"] {
    background-color: #E0EEE5;
    padding: 16px;
    border-radius: 12px;
}
h1, h2, h3 {
    color: #145C50;
}
</style>
""", unsafe_allow_html=True)

st.title("🤖 Churn Prediction")
st.write(
    "Explore customer churn predictions generated "
    "using the trained Random Forest model."
)

# Load prediction results
PREDICTION_FILE = (
    Path(__file__).resolve().parent.parent
    / "customer_churn_predictions.csv"
)

if not PREDICTION_FILE.exists():
    st.error("customer_churn_predictions.csv was not found.")
    st.stop()

@st.cache_data
def load_predictions():
    return pd.read_csv(PREDICTION_FILE)

df = load_predictions()

# Create risk categories
df["risk_level"] = pd.cut(
    df["churn_probability"],
    bins=[-0.001, 0.30, 0.60, 1.0],
    labels=["Low", "Medium", "High"]
)

# Metrics
total = len(df)
predicted_churn = int(df["predicted_churn"].sum())
not_flagged = total - predicted_churn
average_probability = df["churn_probability"].mean() * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Customers Analysed", f"{total:,}")
col2.metric("Predicted Churn", f"{predicted_churn:,}")
col3.metric("Not Flagged", f"{not_flagged:,}")
col4.metric("Average Churn Probability", f"{average_probability:.2f}%")

st.divider()

# Risk distribution
st.subheader("Customer Risk Distribution")

risk_counts = (
    df["risk_level"]
    .value_counts()
    .reindex(["Low", "Medium", "High"], fill_value=0)
    .reset_index()
)

risk_counts.columns = ["Risk Level", "Customers"]

fig = px.bar(
    risk_counts,
    x="Risk Level",
    y="Customers",
    color="Risk Level",
    color_discrete_map={
        "Low": "#62A88A",
        "Medium": "#E8C66A",
        "High": "#E58B83"
    }
)

fig.update_layout(
    paper_bgcolor="#EAF3ED",
    plot_bgcolor="#EAF3ED",
    font_color="#20382E"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# Customer search
st.subheader("Search Customer")

customer_id = st.text_input("Enter Customer ID (msno)")

if customer_id:
    customer = df[
        df["msno"].astype(str) == customer_id.strip()
    ]

    if not customer.empty:
        st.dataframe(customer, use_container_width=True)
    else:
        st.warning("Customer ID not found.")

st.divider()

# Risk filter
st.subheader("Customer Prediction Results")

selected_risk = st.selectbox(
    "Filter by Risk Level",
    ["All", "Low", "Medium", "High"]
)

filtered_df = df.copy()

if selected_risk != "All":
    filtered_df = filtered_df[
        filtered_df["risk_level"] == selected_risk
    ]

filtered_df = filtered_df.sort_values(
    "churn_probability",
    ascending=False
)

st.write(f"Customers displayed: {len(filtered_df):,}")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# Download results
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Prediction Results",
    data=csv,
    file_name="customer_churn_predictions.csv",
    mime="text/csv"
)

st.caption(
    "Predictions were generated using the saved Random Forest model. "
    "Risk categories are probability bands, not separate model predictions."
)
