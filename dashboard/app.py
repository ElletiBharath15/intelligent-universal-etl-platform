import streamlit as st
import pandas as pd
import sys
import os
import json
import plotly.express as px


sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)


from src.extract import extract_data
from src.transform import transform_data
from src.ai_validator import validate_data
from src.analyzer import analyze_data
from src.load import load_data



# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="Intelligent Universal ETL System",
    layout="wide"
)



# -----------------------------
# Title
# -----------------------------

st.title("🤖 Intelligent Universal ETL System")

st.write(
    "AI Powered Data Extraction, Cleaning, Validation and Analysis Dashboard"
)



# -----------------------------
# File Upload
# -----------------------------

uploaded_file = st.file_uploader(
    "Upload CSV or Excel Dataset",
    type=["csv", "xlsx"]
)



if uploaded_file:


    file_path = "data/raw/" + uploaded_file.name


    with open(file_path, "wb") as f:
        f.write(
            uploaded_file.getbuffer()
        )


    st.success(
        "File uploaded successfully!"
    )


    # -----------------------------
    # Extract
    # -----------------------------

    df = extract_data(
        file_path
    )


    # -----------------------------
    # Before Cleaning Metrics
    # -----------------------------

    raw_records = len(df)

    raw_duplicates = df.duplicated().sum()

    raw_missing = df.isnull().sum().sum()



    # -----------------------------
    # Transform
    # -----------------------------

    cleaned_df = transform_data(
        df
    )



    # -----------------------------
    # After Cleaning Metrics
    # -----------------------------

    clean_records = len(cleaned_df)

    clean_duplicates = cleaned_df.duplicated().sum()

    clean_missing = cleaned_df.isnull().sum().sum()



    # -----------------------------
    # AI Validation
    # -----------------------------

    quality_report = validate_data(
        cleaned_df
    )



    # -----------------------------
    # Analysis
    # -----------------------------

    analysis = analyze_data(
        cleaned_df
    )



    # -----------------------------
    # Load Database
    # -----------------------------

    load_data(
        cleaned_df)
    # -----------------------------
    # Universal Search
    # -----------------------------

    st.subheader("🔎 Search Dataset")

    search_column = st.selectbox(
        "Select Column",
        cleaned_df.columns
    )

    search_value = st.text_input(
        "Enter Search Value"
    )

    if search_value:
        result = cleaned_df[
            cleaned_df[search_column]
            .astype(str)
            .str.contains(
                search_value,
                case=False,
                na=False
            )
        ]

        st.write(f"Records Found: {len(result)}")

        st.dataframe(
            result,
            use_container_width=True
        )
    # -----------------------------
    # Before Cleaning
    # -----------------------------

    st.subheader(
        "📌 Before Cleaning (Raw Data)"
    )


    c1, c2, c3 = st.columns(3)


    c1.metric(
        "Raw Records",
        raw_records
    )


    c2.metric(
        "Raw Duplicates",
        raw_duplicates
    )


    c3.metric(
        "Raw Missing Values",
        raw_missing
    )



    # -----------------------------
    # After Cleaning
    # -----------------------------

    st.subheader(
        "🧹 After Cleaning (Transformed Data)"
    )


    c1, c2, c3 = st.columns(3)


    c1.metric(
        "Clean Records",
        clean_records
    )


    c2.metric(
        "Clean Duplicates",
        clean_duplicates
    )


    c3.metric(
        "Clean Missing Values",
        clean_missing
    )



    # -----------------------------
    # Data Quality Score
    # -----------------------------

    st.subheader(
        "📊 Data Quality Score"
    )


    st.metric(
        "Quality Score",
        f'{quality_report["Data Quality Score"]}%'
    )



    # -----------------------------
    # AI Validation Details
    # -----------------------------

    st.subheader(
        "🤖 AI Validation Report"
    )


    c1, c2, c3, c4 = st.columns(4)


    c1.metric(
        "Missing Values",
        quality_report["Missing Values"]
    )


    c2.metric(
        "Duplicates",
        quality_report["Duplicate Records"]
    )


    c3.metric(
        "Outliers",
        quality_report["Outliers Detected"]
    )


    c4.metric(
        "Invalid Patterns",
        quality_report["Invalid Patterns"]
    )



    # -----------------------------
    # Basic Graph
    # -----------------------------

    st.subheader(
        "📈 Basic Data Analysis"
    )


    numeric_columns = cleaned_df.select_dtypes(
        include="number"
    ).columns


    if len(numeric_columns) > 0:


        selected = st.selectbox(
            "Select Numeric Column",
            numeric_columns
        )


        fig = px.histogram(
            cleaned_df,
            x=selected,
            title=f"{selected} Distribution"
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )



    # -----------------------------
    # Cleaned Dataset
    # -----------------------------

    st.subheader(
        "📄 Cleaned Dataset"
    )


    st.dataframe(
        cleaned_df,
        use_container_width=True
    )



    # -----------------------------
    # Download Options
    # -----------------------------

    st.subheader(
        "📥 Download"
    )


    csv = cleaned_df.to_csv(
        index=False
    )


    st.download_button(
        "Download Cleaned Dataset",
        csv,
        "cleaned_dataset.csv",
        "text/csv"
    )



    report_json = json.dumps(
        quality_report,
        indent=4
    )


    st.download_button(
        "Download AI Quality Report",
        report_json,
        "AI_quality_report.json",
        "application/json"
    )