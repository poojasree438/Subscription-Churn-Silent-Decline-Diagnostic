
import streamlit as st
import pandas as pd
import plotly.express as px
from data_loader import load_power_bi_data

st.set_page_config(
    page_title="Silent Decline",
    page_icon="🔍",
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
st.title("🔍 Silent Decline Analysis")

st.write(
    "Identify customers whose listening engagement is declining "
    "before they cancel their subscriptions."
)

# Load dataset
df = load_power_bi_data()

# Prepare data
df["adjusted_decline_percentage"] = pd.to_numeric(
    df["adjusted_decline_percentage"],
    errors="coerce"
)

df["consistent_decline_flag"] = pd.to_numeric(
    df["consistent_decline_flag"],
    errors="coerce"
)

df["is_churn"] = pd.to_numeric(
    df["is_churn"],
    errors="coerce"
)

# Calculate metrics
total_customers = len(df)

consistent_decline = int(
    (df["consistent_decline_flag"] == 1).sum()
)

decline_rate = (
    consistent_decline / total_customers
) * 100 if total_customers else 0

average_decline = df["adjusted_decline_percentage"].mean()

churned_decline = int(
    (
        (df["consistent_decline_flag"] == 1)
        & (df["is_churn"] == 1)
    ).sum()
)

# Display metrics
st.subheader("Silent Decline Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Customers",
    f"{total_customers:,}"
)

col2.metric(
    "Consistent Decline Customers",
    f"{consistent_decline:,}"
)

col3.metric(
    "Consistent Decline Rate",
    f"{decline_rate:.2f}%"
)

col4.metric(
    "Average Adjusted Decline",
    f"{average_decline:.2f}%"
    if pd.notna(average_decline)
    else "N/A"
)

st.divider()

# Consistent decline distribution
st.subheader("Consistent Decline Distribution")

decline_data = pd.DataFrame({
    "Customer Group": [
        "Consistent Decline",
        "No Consistent Decline"
    ],
    "Customers": [
        consistent_decline,
        total_customers - consistent_decline
    ]
})

fig1 = px.pie(
    decline_data,
    names="Customer Group",
    values="Customers",
    hole=0.55,
    color="Customer Group",
    color_discrete_map={
        "Consistent Decline": "#E58B83",
        "No Consistent Decline": "#62A88A"
    }
)

fig1.update_layout(
    paper_bgcolor="#EAF3ED",
    plot_bgcolor="#EAF3ED",
    font_color="#20382E"
)

st.plotly_chart(fig1, use_container_width=True)

st.divider()

# Adjusted decline distribution
st.subheader("Customer Listening Decline Distribution")

valid_decline = df[
    df["adjusted_decline_percentage"].notna()
]

fig2 = px.histogram(
    valid_decline,
    x="adjusted_decline_percentage",
    nbins=40,
    color_discrete_sequence=["#27866B"],
    labels={
        "adjusted_decline_percentage": "Adjusted Decline Percentage"
    }
)

fig2.update_layout(
    paper_bgcolor="#EAF3ED",
    plot_bgcolor="#EAF3ED",
    font_color="#20382E"
)

st.plotly_chart(fig2, use_container_width=True)

st.caption(
    f"Customers with a valid adjusted decline value: "
    f"{len(valid_decline):,}"
)

st.divider()

# Listening trend distribution
st.subheader("Customer Listening Trends")

trend_data = (
    df["listening_trend"]
    .fillna("Unknown")
    .value_counts()
    .reset_index()
)

trend_data.columns = ["Listening Trend", "Customers"]

fig3 = px.bar(
    trend_data,
    x="Listening Trend",
    y="Customers",
    color="Listening Trend",
    text_auto=True
)

fig3.update_layout(
    paper_bgcolor="#EAF3ED",
    plot_bgcolor="#EAF3ED",
    font_color="#20382E",
    showlegend=False
)

st.plotly_chart(fig3, use_container_width=True)

st.divider()

# Decline and churn comparison
st.subheader("Consistent Decline and Churn Comparison")

comparison = pd.DataFrame({
    "Customer Group": [
        "Consistent Decline",
        "No Consistent Decline"
    ],
    "Churned Customers": [
        churned_decline,
        int(
            (
                (df["consistent_decline_flag"] != 1)
                & (df["is_churn"] == 1)
            ).sum()
        )
    ]
})

fig4 = px.bar(
    comparison,
    x="Customer Group",
    y="Churned Customers",
    color="Customer Group",
    text_auto=True,
    color_discrete_sequence=["#62A88A", "#E58B83"]
)

fig4.update_layout(
    paper_bgcolor="#EAF3ED",
    plot_bgcolor="#EAF3ED",
    font_color="#20382E",
    showlegend=False
)

st.plotly_chart(fig4, use_container_width=True)

st.caption(
    "Note: These are historical dataset patterns. "
    "Consistent decline does not automatically mean a customer will churn."
)
