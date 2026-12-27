                      SUBSCRIPTION CHURN & SILENT DECLINE DIAGNOSTIC

Customer Behaviour Analytics | Machine Learning | Business Intelligence | Interactive Web Application


1.PROJECT OVERVIEW

Subscription Churn & Silent Decline Diagnostic is an end-to-end data analytics and machine learning project that investigates why customers stop using a subscription-based music streaming service.

The project goes beyond traditional churn analysis by examining changes in customer listening behaviour before subscription cancellation.

For example, when a previously active customer gradually reduces listening hours, active days and song diversity, it may indicate declining engagement.

Main Goal: Identify patterns of declining customer engagement, analyse churn behaviour, develop churn classification models and generate actionable business insights to support customer retention strategies.

2.DATASET

Source: Public KKBox Churn Prediction Dataset

Datasets Used:
- Members – Customer demographic information.
- Transactions – Subscription payments, renewals and cancellations.
- User Logs – Customer listening activity and engagement.
- Train – Customer churn labels.

Prepared Power BI Dataset:
- 781,834 customer records
- 24 analytical columns

3.PROJECT WORKFLOW

1.Data Cleaning – Python
- Cleaned large customer listening datasets.
- Checked missing values, duplicates and data consistency.
- Prepared datasets for analysis.

2.Data Analysis – Excel
- Validated and organised cleaned customer data.
- Prepared data for further analysis.

3.Database Analysis – MySQL
- Implemented 88 SQL analysis queries.
- Used JOINs, CTEs, aggregate functions and subqueries.
- Created customer-level analytical views.
- Examined subscription and listening behaviour.

4.Behavioural Analysis – Python
- Performed Exploratory Data Analysis (EDA).
- Compared recent and previous listening activity.
- Analysed engagement decline patterns.
- Prepared features for churn classification.

5.Machine Learning – Random Forest
- Developed a Random Forest classification model.
- Analysed customer and subscription features.
- Evaluated predictions using ROC-AUC, Precision, Recall, F1-Score and a Confusion Matrix.
- Examined feature importance.

6.Business Intelligence – Power BI

Created a five-page interactive dashboard:
- Business Overview
- Listening Behaviour
- Silent Decline Analysis
- Churn Risk Insights
- Model Performance

7.Interactive Web Application – Python & Streamlit

Developed an interactive web application to present the project's analytics and machine learning results in one interface.

Application Modules:

   Module                 Functionality 
 Business Overview -Customer statistics and churn distribution 
 Listening Behaviour-Compare customer listening patterns 
 Silent Decline-Explore declining engagement indicators 
 Churn Prediction-Explore customer churn probabilities and predictions 
 Model Performance-View classification metrics and confusion matrix 
 Business Insights-Examine analytical findings and business recommendations 

Interactive Features:
- Interactive Plotly charts and visualisations.
- Customer ID search.
- Churn risk category filtering.
- Customer-level prediction results.
- Sortable prediction tables.
- Downloadable filtered prediction results.
- Interactive navigation between analytics modules.

Technology: Streamlit, Python, Pandas, NumPy and Plotly.

4.KEY FINDINGS AND MODEL PERFORMANCE

- Analysed approximately 781,834 customer records.
- Identified 392,328 customers flagged for declining listening engagement using the    
  project's behavioural definition.
- Examined the relationship between declining engagement and subscription churn.
- Developed an initial Random Forest churn classification model.

Final Model Test Results

Evaluation Metric Score 

 ROC-AUC-0.562 
 Precision-0.110 
 Recall-0.495 
 F1-Score-0.180 

The model provides an initial baseline and requires further improvement before practical deployment.

5.TECHNOLOGIES USED

 Category    Technologies |

 Programming-Python 
 Data Analysis-Pandas, NumPy 
 Database-MySQL 
 Visualisation-Power BI, Plotly, Excel 
 Machine Learning-Scikit-learn, Random Forest 
 Web Application-Streamlit 
 Development Tools-Jupyter Notebook, Google Colab, MySQL Workbench 

6.TECHNICAL SKILLS DEMONSTRATED

Data Cleaning | Data Preprocessing | Exploratory Data Analysis (EDA) | Customer Behaviour Analytics | Customer Churn Analysis | Silent Engagement Decline | SQL Query Optimisation | Python Programming | Feature Engineering | Random Forest Classification | Machine Learning | Model Evaluation | Feature Importance | Data Visualisation | Power BI Dashboard Development | Interactive Web Application Development | Business Intelligence | Data-Driven Decision Making

7.PROJECT OUTCOME

Built an end-to-end analytics solution combining customer listening behaviour, subscription transaction analysis, SQL-based data processing, machine learning and interactive visualisation.

The project demonstrates how declining customer engagement can be studied as a potential early indicator of subscription churn, helping businesses better understand customer behaviour and explore retention opportunities.

The interactive web application brings together key analytical findings, customer-level prediction results and business insights in a single interface.

8.HOW TO RUN THE WEB APPLICATION

Clone or download the project repository.

Install the required dependencies:
pip install -r requirements.txt

Run the application:
python -m streamlit run app.py

Open the local URL displayed in the terminal to access the application.

9.PROJECT INFORMATION

-Project Title: Subscription Churn & Silent Decline Diagnostic
-Project Type: End-to-End Data Analytics and Machine Learning
-Domain: Music Streaming / Subscription Analytics
-Dataset: Public KKBox Churn Prediction Dataset
-Primary Objective: Customer Engagement Analysis and Churn Risk Assessment



Keywords: Data Analyst, Python, SQL, Excel, Power BI, Streamlit, Machine Learning, Random Forest, Customer Analytics, Churn Prediction, Customer Retention, Behavioural Analytics, Business Intelligence, Interactive Dashboard, Data Visualisation, End-to-End Data Analytics.