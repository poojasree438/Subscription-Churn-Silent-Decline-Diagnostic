
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Model Performance",
    page_icon="📈",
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

st.title("📈 Model Performance")

st.write(
    "Evaluation results of the Random Forest customer churn classification model."
)

# Reported evaluation metrics
precision = 0.11
recall = 0.49
f1_score = 0.18
roc_auc = 0.56

col1, col2, col3, col4 = st.columns(4)

col1.metric("Precision", f"{precision:.2f}")
col2.metric("Recall", f"{recall:.2f}")
col3.metric("F1 Score", f"{f1_score:.2f}")
col4.metric("ROC-AUC", f"{roc_auc:.2f}")

st.divider()

# Confusion matrix
st.subheader("Confusion Matrix")

confusion_matrix = pd.DataFrame(
    [[62281, 43970], [5573, 5452]],
    index=["Actual Not Churn", "Actual Churn"],
    columns=["Predicted Not Churn", "Predicted Churn"]
)

fig1 = px.imshow(
    confusion_matrix,
    text_auto=True,
    color_continuous_scale="Greens",
    labels={
        "x": "Predicted Class",
        "y": "Actual Class",
        "color": "Customers"
    }
)

fig1.update_layout(
    paper_bgcolor="#EAF3ED",
    plot_bgcolor="#EAF3ED",
    font_color="#20382E"
)

st.plotly_chart(fig1, use_container_width=True)

st.divider()

# Metric comparison
st.subheader("Classification Metric Comparison")

metrics_data = pd.DataFrame({
    "Metric": ["Precision", "Recall", "F1 Score", "ROC-AUC"],
    "Score": [precision, recall, f1_score, roc_auc]
})

fig2 = px.bar(
    metrics_data,
    x="Metric",
    y="Score",
    text_auto=".2f",
    color="Metric",
    color_discrete_sequence=[
        "#62A88A", "#27866B", "#85B9A0", "#E8BE69"
    ]
)

fig2.update_layout(
    paper_bgcolor="#EAF3ED",
    plot_bgcolor="#EAF3ED",
    font_color="#20382E",
    showlegend=False,
    yaxis_range=[0, 1]
)

st.plotly_chart(fig2, use_container_width=True)

st.divider()

# Interpretation
st.subheader("Model Evaluation Summary")

st.write("""
- **Precision:** A relatively small proportion of customers flagged by the model actually churned.
- **Recall:** The model identified approximately 49% of actual churn cases.
- **F1 Score:** The combined precision and recall score is low.
- **ROC-AUC:** The model shows limited ability to distinguish churned from non-churned customers.
""")

st.warning(
    "The current Random Forest model has limited predictive performance. "
    "Its predictions should be treated as exploratory rather than production-ready."
)

st.caption(
    "These metrics represent the previously reported model evaluation, "
    "not a fresh evaluation of the 50,000-customer prediction sample."
)
