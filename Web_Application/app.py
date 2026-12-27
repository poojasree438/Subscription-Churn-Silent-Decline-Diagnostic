
import streamlit as st

st.set_page_config(
    page_title="Subscription Intelligence",
    page_icon="🎵",
    layout="wide"
)

# Application theme
st.markdown("""
<style>
.stApp {
    background-color: #F0F7F2;
}

[data-testid="stSidebar"] {
    background-color: #E8F5EF;
}

[data-testid="stSidebar"] * {
    color: #174A40;
}

h1, h2, h3 {
    color: #145C50;
}
</style>
""", unsafe_allow_html=True)


# Home page
def home_page():

    st.title("🎵 Subscription Intelligence")

    st.subheader("Subscription Churn & Silent Decline Diagnostic")

    st.write(
        "An interactive analytics application designed to understand "
        "customer listening behaviour, identify silent decline patterns, "
        "and analyse subscription churn risk."
    )

    st.divider()

    st.subheader("Project Modules")

    col1, col2, col3 = st.columns(3)

    col1.info("📊 Business Overview\n\nCustomer statistics and churn trends.")

    col2.info("🎧 Listening Behaviour\n\nAnalyse customer listening patterns.")

    col3.info("🔍 Silent Decline\n\nIdentify declining customer engagement.")

    st.divider()

    st.subheader("Project Workflow")

    st.write(
        "Data Cleaning → SQL Analysis → Python EDA → "
        "Machine Learning → Power BI → Interactive Web Application"
    )


# Sidebar navigation with icons
pages = [
    st.Page(home_page, title="Home", icon="🏠", default=True),
    st.Page("pages/1_Business_Overview.py",
            title="Business Overview", icon="📊"),
    st.Page("pages/2_Listening_Behaviour.py",
            title="Listening Behaviour", icon="🎧"),
    st.Page("pages/3_Silent_Decline.py",
            title="Silent Decline", icon="🔍"),
    st.Page("pages/4_Churn_Prediction.py",
            title="Churn Prediction", icon="🤖"),
    st.Page("pages/5_Model_Performance.py",
            title="Model Performance", icon="📈"),
    st.Page("pages/6_Business_Insights.py",
            title="Business Insights", icon="💡")
]

navigation = st.navigation(pages, position="sidebar")

navigation.run()
