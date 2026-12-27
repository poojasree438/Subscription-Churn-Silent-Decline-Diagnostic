
import streamlit as st
import pandas as pd
import plotly.express as px
from data_loader import load_power_bi_data

st.set_page_config(
    page_title="Business Overview",
    page_icon="📊",
    layout="wide"
)

# Page styling
st.markdown("""
<style>
.stApp {
    background-color: #F0F7F2;
}

[data-testid="stMetric"] {
    background-color: #E0EEE5;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stPlotlyChart"] {
    background-color: #EAF3ED;
    padding: 12px;
    border-radius: 12px;
}

h1, h2, h3 {
    color: #145C50;
}
</style>
""", unsafe_allow_html=True)

# Page heading
st.title("📊 Business Overview")
st.write(
    "A summary of customer activity and subscription churn."
)

# Load dataset
df = load_power_bi_data()

# Calculate business metrics
total_customers = len(df)
churned = int(df["is_churn"].sum())
active = total_customers - churned
churn_rate = (churned / total_customers) * 100

# Display metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", f"{total_customers:,}")
col2.metric("Churned Customers", f"{churned:,}")
col3.metric("Non-Churned Customers", f"{active:,}")
col4.metric("Churn Rate", f"{churn_rate:.2f}%")

st.divider()

# Churn distribution chart
st.subheader("Customer Churn Distribution")

chart_data = pd.DataFrame({
    "Customer Status": ["Non-Churned", "Churned"],
    "Customers": [active, churned]
})

fig = px.pie(
    chart_data,
    names="Customer Status",
    values="Customers",
    hole=0.55,
    color="Customer Status",
    color_discrete_map={
        "Non-Churned": "#62A88A",
        "Churned": "#E58B83"
    }
)

fig.update_layout(
    paper_bgcolor="#EAF3ED",
    plot_bgcolor="#EAF3ED",
    font_color="#20382E",
    margin=dict(t=35, b=25, l=25, r=25)
)

st.plotly_chart(fig, use_container_width=True)

st.caption(
    "Source: powerbi_dashboard_data.csv"
)
