
import streamlit as st
import pandas as pd
import plotly.express as px
from data_loader import load_power_bi_data

st.set_page_config(
    page_title="Business Insights",
    page_icon="💡",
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

st.title("💡 Business Insights")

st.write(
    "Explore important customer behaviour patterns and "
    "their relationship with subscription churn."
)

# Load dataset
df = load_power_bi_data()

# Prepare columns
numeric_columns = [
    "is_churn",
    "jan_hours",
    "feb_hours",
    "jan_active_days",
    "feb_active_days",
    "jan_unique_songs",
    "feb_unique_songs",
    "consistent_decline_flag"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Calculate metrics
total = len(df)

churned = int(df["is_churn"].sum())

churn_rate = (
    churned / total * 100
    if total > 0 else 0
)

declining = int(
    (df["consistent_decline_flag"] == 1).sum()
)

# Key metrics
st.subheader("Key Business Indicators")

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", f"{total:,}")
col2.metric("Overall Churn Rate", f"{churn_rate:.2f}%")
col3.metric("Consistent Decline Customers", f"{declining:,}")

st.divider()

# Churn rate by decline status
st.subheader("Churn Rate by Listening Decline Status")

decline_groups = (
    df.groupby("consistent_decline_flag", dropna=False)
    .agg(
        Customers=("is_churn", "size"),
        Churned=("is_churn", "sum")
    )
    .reset_index()
)

decline_groups["Churn Rate (%)"] = (
    decline_groups["Churned"]
    / decline_groups["Customers"]
    * 100
)

decline_groups["Decline Status"] = decline_groups[
    "consistent_decline_flag"
].map({
    0: "No Consistent Decline",
    1: "Consistent Decline"
}).fillna("Unknown")

fig1 = px.bar(
    decline_groups,
    x="Decline Status",
    y="Churn Rate (%)",
    text_auto=".2f",
    color="Decline Status",
    color_discrete_sequence=["#62A88A", "#E58B83"]
)

fig1.update_layout(
    paper_bgcolor="#EAF3ED",
    plot_bgcolor="#EAF3ED",
    font_color="#20382E",
    showlegend=False
)

st.plotly_chart(fig1, use_container_width=True)

st.divider()

# Monthly listening comparison by churn status
st.subheader("Listening Hours by Customer Churn Status")

hours_comparison = df.groupby("is_churn")[
    ["jan_hours", "feb_hours"]
].mean().reset_index()

hours_comparison["Customer Status"] = hours_comparison[
    "is_churn"
].map({
    0: "Non-Churned",
    1: "Churned"
})

hours_comparison = hours_comparison.melt(
    id_vars="Customer Status",
    value_vars=["jan_hours", "feb_hours"],
    var_name="Month",
    value_name="Average Listening Hours"
)

hours_comparison["Month"] = hours_comparison["Month"].map({
    "jan_hours": "January",
    "feb_hours": "February"
})

fig2 = px.bar(
    hours_comparison,
    x="Customer Status",
    y="Average Listening Hours",
    color="Month",
    barmode="group",
    text_auto=".2f",
    color_discrete_map={
        "January": "#85B9A0",
        "February": "#27866B"
    }
)

fig2.update_layout(
    paper_bgcolor="#EAF3ED",
    plot_bgcolor="#EAF3ED",
    font_color="#20382E"
)

st.plotly_chart(fig2, use_container_width=True)

st.divider()

# Unique songs by churn status
st.subheader("Unique Songs by Customer Churn Status")

songs_comparison = df.groupby("is_churn")[
    ["jan_unique_songs", "feb_unique_songs"]
].mean().reset_index()

songs_comparison["Customer Status"] = songs_comparison[
    "is_churn"
].map({
    0: "Non-Churned",
    1: "Churned"
})

songs_comparison = songs_comparison.melt(
    id_vars="Customer Status",
    value_vars=["jan_unique_songs", "feb_unique_songs"],
    var_name="Month",
    value_name="Average Unique Songs"
)

songs_comparison["Month"] = songs_comparison["Month"].map({
    "jan_unique_songs": "January",
    "feb_unique_songs": "February"
})

fig3 = px.bar(
    songs_comparison,
    x="Customer Status",
    y="Average Unique Songs",
    color="Month",
    barmode="group",
    text_auto=".2f",
    color_discrete_map={
        "January": "#85B9A0",
        "February": "#27866B"
    }
)

fig3.update_layout(
    paper_bgcolor="#EAF3ED",
    plot_bgcolor="#EAF3ED",
    font_color="#20382E"
)

st.plotly_chart(fig3, use_container_width=True)

st.divider()

# Business recommendations
st.subheader("Business Recommendations")

st.markdown("""
1. **Monitor declining engagement:** Track customers with consistent reductions in listening activity.
2. **Improve retention campaigns:** Consider targeted engagement campaigns for customers showing declining activity.
3. **Track listening behaviour:** Compare monthly listening hours, active days and unique songs.
4. **Evaluate churn risk carefully:** Use model predictions as indicators for further investigation, not confirmed cancellations.
5. **Measure retention outcomes:** Monitor whether engagement campaigns improve customer activity over time.
""")

st.caption(
    "Insights are derived from historical customer behaviour "
    "in the KKBox dataset."
)
