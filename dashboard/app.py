import streamlit as st
import pandas as pd
import os
import pickle

# ==================================================
# PAGE CONFIG
# ==================================================
st.set_page_config(
    page_title="COVID-19 Early Case Trend Analysis",
    page_icon="🦠",
    layout="wide"
)

# ==================================================
# PATHS
# ==================================================
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "images")

# ==================================================
# LOAD DATA
# ==================================================
@st.cache_data
def load_data():
    csv_path = os.path.join(BASE_DIR, "data", "patient.csv")
    return pd.read_csv(csv_path)

df = load_data()

# ==================================================
# LOAD MODEL
# ==================================================
model = None
model_path = os.path.join(BASE_DIR, "model.pkl")

if os.path.exists(model_path):
    with open(model_path, "rb") as f:
        model = pickle.load(f)

# ==================================================
# SIDEBAR
# ==================================================
st.sidebar.title("🦠 COVID Dashboard")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Dataset Overview",
        "Trend Analysis",
        "Demographic Analysis",
        "Regional Analysis",
        "Recovery Analysis",
        "Recovery Prediction",
        "Insights"
    ]
)

# ==================================================
# HOME
# ==================================================
if page == "Home":

    st.title("🦠 COVID-19 Early Case Trend Analysis Dashboard")

    st.markdown("""
    ### Project Overview

    This dashboard analyzes COVID-19 patient data to understand:

    - COVID-19 case trends
    - Demographic distribution
    - Regional outbreak patterns
    - Infection transmission sources
    - Recovery duration patterns
    - Recovery time estimation
    """)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Cases", len(df))
    col2.metric("Recovered", df["released_date"].notna().sum())
    col3.metric("Deceased", df["deceased_date"].notna().sum())
    col4.metric("Countries", df["country"].nunique())

    st.markdown("---")

    st.subheader("Project Objective")

    st.write("""
    To analyze COVID-19 patient data, identify infection trends,
    demographic characteristics, regional outbreak patterns,
    and develop an interactive dashboard with recovery prediction capability.
    """)

# ==================================================
# DATASET OVERVIEW
# ==================================================
elif page == "Dataset Overview":

    st.title("📊 Dataset Overview")

    st.subheader("Dataset Shape")

    st.write(f"Rows : {df.shape[0]}")
    st.write(f"Columns : {df.shape[1]}")

    st.subheader("Dataset Columns")

    st.write(df.columns.tolist())

    st.subheader("Sample Records")

    st.dataframe(df.head())

    st.subheader("Missing Values Analysis")

    missing_df = pd.DataFrame({
        "Missing Count": df.isnull().sum(),
        "Percentage (%)":
        round((df.isnull().sum()/len(df))*100, 2)
    })

    st.dataframe(
        missing_df.sort_values(
            by="Percentage (%)",
            ascending=False
        )
    )

    st.info(
        "Several demographic and recovery-related attributes contain "
        "a high percentage of missing values, limiting advanced modeling."
    )

# ==================================================
# TREND ANALYSIS
# ==================================================
elif page == "Trend Analysis":

    st.title("📈 Trend Analysis")

    daily_path = os.path.join(
        IMAGE_DIR,
        "daily_cases_trend.png"
    )

    monthly_path = os.path.join(
        IMAGE_DIR,
        "monthly_cases.png"
    )

    st.subheader("Daily Case Trend")

    if os.path.exists(daily_path):
        st.image(daily_path, use_container_width=True)

        st.markdown("""
        **Interpretation**

        Daily trend analysis shows the progression of confirmed COVID-19 cases over time.
        The rapid increase in cases indicates accelerated transmission during the outbreak period.
        """)

    else:
        st.warning("daily_cases_trend.png not found")

    st.subheader("Monthly Case Trend")

    if os.path.exists(monthly_path):
        st.image(monthly_path, use_container_width=True)

        st.markdown("""
        **Interpretation**

        February recorded the highest number of confirmed cases,
        indicating the peak outbreak period represented in the dataset.
        """)

    else:
        st.warning("monthly_cases.png not found")

# ==================================================
# DEMOGRAPHIC ANALYSIS
# ==================================================
elif page == "Demographic Analysis":

    st.title("👥 Demographic Analysis")

    age_path = os.path.join(
        IMAGE_DIR,
        "age_group_distribution.png"
    )

    gender_path = os.path.join(
        IMAGE_DIR,
        "gender_distribution.png"
    )

    st.subheader("Age Group Distribution")

    if os.path.exists(age_path):
        st.image(age_path, use_container_width=True)

        st.markdown("""
        **Interpretation**

        Patients aged 51–65 years represented the most affected age group,
        followed by individuals aged 19–35 years.
        """)

    else:
        st.warning("age_group_distribution.png not found")

    st.subheader("Gender Distribution")

    if os.path.exists(gender_path):
        st.image(gender_path, use_container_width=True)

        st.markdown("""
        **Interpretation**

        Among available records, male and female cases were nearly equally distributed.
        However, a large number of records lacked gender information.
        """)

    else:
        st.warning("gender_distribution.png not found")

# ==================================================
# REGIONAL ANALYSIS
# ==================================================
elif page == "Regional Analysis":

    st.title("🌍 Regional & Infection Analysis")

    region_path = os.path.join(
        IMAGE_DIR,
        "regional_analysis.png"
    )

    infection_path = os.path.join(
        IMAGE_DIR,
        "infection_sources.png"
    )

    st.subheader("Regional Distribution")

    if os.path.exists(region_path):
        st.image(region_path, use_container_width=True)

        st.markdown("""
        **Interpretation**

        Gyeongsangbuk-do and the Capital Area recorded the highest number
        of reported cases, indicating major outbreak hotspots.
        """)

    else:
        st.warning("regional_analysis.png not found")

    st.subheader("Infection Source Analysis")

    if os.path.exists(infection_path):
        st.image(infection_path, use_container_width=True)

        st.markdown("""
        **Interpretation**

        Contact with infected patients was the leading transmission source,
        emphasizing the importance of contact tracing and isolation measures.
        """)

    else:
        st.warning("infection_sources.png not found")

# ==================================================
# RECOVERY ANALYSIS
# ==================================================
elif page == "Recovery Analysis":

    st.title("🏥 Recovery Analysis")

    hist_path = os.path.join(
        IMAGE_DIR,
        "recovery_duration_histogram.png"
    )

    box_path = os.path.join(
        IMAGE_DIR,
        "recovery_duration_boxplot.png"
    )

    st.subheader("Recovery Duration Distribution")

    if os.path.exists(hist_path):
        st.image(hist_path, use_container_width=True)

        st.markdown("""
        **Interpretation**

        Most patients recovered within two to three weeks after diagnosis.
        """)

    else:
        st.warning("recovery_duration_histogram.png not found")

    st.subheader("Recovery Duration Boxplot")

    if os.path.exists(box_path):
        st.image(box_path, use_container_width=True)

    else:
        st.warning("recovery_duration_boxplot.png not found")

    st.markdown("""
    ### Recovery Statistics

    - Average Recovery Time: **15.1 Days**
    - Minimum Recovery Time: **7 Days**
    - Maximum Recovery Time: **24 Days**
    """)

# ==================================================
# RECOVERY PREDICTION
# ==================================================
elif page == "Recovery Prediction":

    st.title("🤖 Recovery Time Estimator")

    st.write(
        "Estimate expected recovery duration based on patient age."
    )

    age = st.slider(
        "Patient Age",
        min_value=1,
        max_value=90,
        value=35
    )

    if st.button("Predict Recovery Time"):

        if model is not None:

            prediction = model.predict([[age]])[0]

            st.success(
                f"Estimated Recovery Time: {prediction:.1f} Days"
            )

        else:
            st.error(
                "Model file not found. Please generate model.pkl first."
            )

    st.info(
        "Prediction is based on limited recovery records available in the dataset."
    )

# ==================================================
# INSIGHTS
# ==================================================
elif page == "Insights":

    st.title("💡 Key Insights")

    st.markdown("""
    ### Major Findings

    1. Dataset contains 4212 COVID-19 patient records.

    2. Most patients were reported in an isolated state.

    3. South Korea accounted for nearly all reported cases.

    4. February represented the peak outbreak month.

    5. Patients aged 51–65 years were most affected.

    6. Gyeongsangbuk-do and Capital Area were major hotspots.

    7. Contact with infected patients was the primary infection source.

    8. Average recovery duration was approximately 15 days.

    9. Significant missing values limited predictive modeling.

    10. Recovery estimation was developed using available recovery records.
    """)

    st.success("Exploratory Data Analysis Completed Successfully ✅")

# ==================================================
# FOOTER
# ==================================================
st.markdown("---")
st.markdown(
    """
    <center>
    <b>Developed By:</b><br>
    Navkiran Kaur Brar<br>
    UID: 24BAI70312
    </center>
    """,
    unsafe_allow_html=True
)