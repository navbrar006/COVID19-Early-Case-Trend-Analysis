COVID-19 Early Case Trend Analysis and Recovery Prediction Dashboard
Project Overview

This project focuses on the exploratory analysis of COVID-19 patient data to identify outbreak trends, demographic patterns, regional distribution, infection sources, and recovery behavior. An interactive Streamlit dashboard has been developed to visualize the findings and provide a simple recovery time estimation feature.

The project combines Data Analysis, Data Visualization, Machine Learning, and Dashboard Development to provide meaningful insights from COVID-19 patient records.

Objective

The primary objectives of this project are:

Analyze COVID-19 patient records.
Study daily and monthly case trends.
Identify affected age groups and gender distribution.
Analyze regional outbreak patterns.
Investigate infection transmission sources.
Examine patient recovery duration.
Develop an interactive dashboard for visualization.
Implement a recovery time estimation model.

Dataset Information

Dataset: COVID-19 Patient Dataset

Source: Korea COVID-19 Open Dataset

Dataset Statistics
Total Records: 4212
Total Features: 14
Country Coverage:
Korea: 4203
China: 8
Mongolia: 1
Features Included
Patient ID
Gender
Birth Year
Country
Region
Infection Reason
Infection Order
Confirmed Date
Released Date
Deceased Date
Patient Status


Technologies Used
Programming Language
Python
Libraries
Pandas
NumPy
Matplotlib
Seaborn
Scikit-Learn
Streamlit
Tools
VS Code
Git
GitHub

Data Preprocessing

The following preprocessing steps were performed:

Dataset loading and inspection
Missing value analysis
Duplicate record checking
Date conversion
Feature engineering
New Features Created
Age
Age = 2020 − Birth Year
Recovery Days
Recovery Days = Released Date − Confirmed Date
Exploratory Data Analysis (EDA)
1. Daily Case Trend Analysis

Purpose:

To analyze how COVID-19 cases evolved on a day-to-day basis.

Key Finding:

A rapid increase in confirmed cases was observed during the outbreak period.

2. Monthly Case Trend Analysis

Purpose:

To identify peak outbreak months.

Key Finding:

February recorded the highest number of confirmed cases.

3. Age Group Analysis

Purpose:

To determine which age groups were most affected.

Key Finding:

The 51–65 age group reported the highest number of cases.

4. Gender Distribution Analysis

Purpose:

To examine the distribution of cases among male and female patients.

Key Finding:

Male and female cases were nearly equally distributed among available records.

5. Regional Analysis

Purpose:

To identify geographical hotspots of infection.

Key Finding:

Gyeongsangbuk-do and Capital Area reported the highest number of cases.

6. Infection Source Analysis

Purpose:

To investigate the major sources of transmission.

Key Finding:

Contact with infected patients was the most common infection source.

7. Recovery Duration Analysis

Purpose:

To study patient recovery behavior.

Key Findings:

Average Recovery Time: 15.1 Days
Minimum Recovery Time: 7 Days
Maximum Recovery Time: 24 Days
Machine Learning Module
Recovery Time Estimation

A Linear Regression model was developed to estimate recovery duration based on patient age.

Input
Patient Age
Output
Estimated Recovery Time (Days)
Note

Due to the limited number of recovered patient records available in the dataset, the model should be considered a recovery time estimator rather than a highly accurate clinical prediction system.

Dashboard Features

The Streamlit dashboard provides:

Dataset Overview
Trend Analysis
Demographic Analysis
Regional Analysis
Infection Source Analysis
Recovery Analysis
Recovery Time Estimation


Key Insights Summary
Project Structure
Minor_covid/
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── patient.csv
│
├── images/
│   ├── daily_cases_trend.png
│   ├── monthly_cases.png
│   ├── age_group_distribution.png
│   ├── gender_distribution.png
│   ├── regional_analysis.png
│   ├── infection_sources.png
│   ├── recovery_duration_histogram.png
│   └── recovery_duration_boxplot.png
│
├── train_model.py
├── model.pkl
├── requirements.txt
├── README.md
└── .gitignore

How to Run the Project
Step 1: Clone Repository
git clone <repository-link>
Step 2: Navigate to Project Folder
cd Minor_covid
Step 3: Install Dependencies
pip install -r requirements.txt
Step 4: Run Streamlit Dashboard
streamlit run dashboard/app.py
Key Insights
Majority of patients were in isolated status.
South Korea accounted for almost all reported cases.
February was the peak outbreak month.
Patients aged 51–65 years were most affected.
Contact tracing remains critical as direct patient contact was the leading transmission source.
Average recovery duration was approximately 15 days.
Future Scope
Use larger and more complete datasets.
Improve prediction accuracy using additional patient features.
Deploy the dashboard on Streamlit Cloud.
Add real-time COVID-19 data integration.
Implement advanced machine learning models.
Developer

Navkiran Kaur Brar
UID: 24BAI70312
Program: BE CSE (AI & ML)

License

This project is developed for academic and educational purposes