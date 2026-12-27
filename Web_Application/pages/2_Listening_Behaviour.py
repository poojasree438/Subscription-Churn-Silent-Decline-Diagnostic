
import streamlit as st
import pandas as pd
import plotly.express as px
from data_loader import load_power_bi_data

st.set_page_config(
    page_title="Listening Behaviour",
    page_icon="🎧",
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
st.title("🎧 Listening Behaviour")
st.write(
    "Compare customer listening activity between January and February."
)

# Load dataset
df = load_power_bi_data()

# Convert listening columns to numeric
columns = [
    "jan_hours", "feb_hours",
    "jan_active_days", "feb_active_days",
    "jan_unique_songs", "feb_unique_songs"
]

for column in columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Calculate average values
jan_hours = df["jan_hours"].mean()
feb_hours = df["feb_hours"].mean()

jan_days = df["jan_active_days"].mean()
feb_days = df["feb_active_days"].mean()

jan_songs = df["jan_unique_songs"].mean()
feb_songs = df["feb_unique_songs"].mean()

# Display key metrics
st.subheader("Monthly Listening Summary")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Average Listening Hours",
    f"{feb_hours:.2f}",
    delta=f"{feb_hours - jan_hours:.2f} hours"
)

col2.metric(
    "Average Active Days",
    f"{feb_days:.2f}",
    delta=f"{feb_days - jan_days:.2f} days"
)

col3.metric(
    "Average Unique Songs",
    f"{feb_songs:.2f}",
    delta=f"{feb_songs - jan_songs:.2f} songs"
)

st.caption("Each metric shows February's average, compared with January.")

st.divider()

# Listening hours comparison
st.subheader("Monthly Listening Hours")

hours_data = pd.DataFrame({
    "Month": ["January", "February"],
    "Average Hours": [jan_hours, feb_hours]
})

fig1 = px.bar(
    hours_data,
    x="Month",
    y="Average Hours",
    color="Month",
    text_auto=".2f",
    color_discrete_map={
        "January": "#85B9A0",
        "February": "#27866B"
    }
)

fig1.update_layout(
    paper_bgcolor="#EAF3ED",
    plot_bgcolor="#EAF3ED",
    font_color="#20382E",
    showlegend=False
)

st.plotly_chart(fig1, use_container_width=True)

st.divider()

# Active days comparison
st.subheader("Customer Active Days")

days_data = pd.DataFrame({
    "Month": ["January", "February"],
    "Average Active Days": [jan_days, feb_days]
})

fig2 = px.bar(
    days_data,
    x="Month",
    y="Average Active Days",
    color="Month",
    text_auto=".2f",
    color_discrete_map={
        "January": "#85B9A0",
        "February": "#27866B"
    }
)

fig2.update_layout(
    paper_bgcolor="#EAF3ED",
    plot_bgcolor="#EAF3ED",
    font_color="#20382E",
    showlegend=False
)

st.plotly_chart(fig2, use_container_width=True)

st.divider()

# Unique songs comparison
st.subheader("Unique Songs Played")

songs_data = pd.DataFrame({
    "Month": ["January", "February"],
    "Average Unique Songs": [jan_songs, feb_songs]
})

fig3 = px.bar(
    songs_data,
    x="Month",
    y="Average Unique Songs",
    color="Month",
    text_auto=".2f",
    color_discrete_map={
        "January": "#85B9A0",
        "February": "#27866B"
    }
)

fig3.update_layout(
    paper_bgcolor="#EAF3ED",
    plot_bgcolor="#EAF3ED",
    font_color="#20382E",
    showlegend=False
)

st.plotly_chart(fig3, use_container_width=True)

st.caption(
    "Source: powerbi_dashboard_data.csv | "
    "Values represent customer averages."
)
