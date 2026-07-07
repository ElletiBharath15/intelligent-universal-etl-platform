from src.logger import logger
import pandas as pd
import numpy as np
import re


def validate_data(df):
    """
    AI-style universal data quality validation engine.
    Works with any structured dataset.
    """

    logger.info("Starting AI Data Validation...")

    print("\n🤖 Starting AI Data Validation...")


    report = {}

    total_rows = len(df)
    total_columns = len(df.columns)


    # -----------------------------
    # Basic Information
    # -----------------------------

    report["Total Records"] = total_rows
    report["Total Columns"] = total_columns



    # -----------------------------
    # Missing Value Detection
    # -----------------------------

    missing_values = df.isnull().sum()

    missing_count = missing_values.sum()

    report["Missing Values"] = int(missing_count)



    # -----------------------------
    # Duplicate Detection
    # -----------------------------

    duplicate_count = df.duplicated().sum()

    report["Duplicate Records"] = int(duplicate_count)



    # -----------------------------
    # Outlier Detection
    # IQR Method
    # -----------------------------

    outlier_count = 0


    numeric_columns = df.select_dtypes(
        include=np.number
    ).columns


    for column in numeric_columns:

        Q1 = df[column].quantile(0.25)

        Q3 = df[column].quantile(0.75)

        IQR = Q3 - Q1


        lower_limit = Q1 - 1.5 * IQR

        upper_limit = Q3 + 1.5 * IQR


        outliers = df[
            (df[column] < lower_limit) |
            (df[column] > upper_limit)
        ]


        outlier_count += len(outliers)



    report["Outliers Detected"] = int(outlier_count)



    # -----------------------------
    # Invalid Pattern Detection
    # -----------------------------

    invalid_patterns = 0


    for column in df.select_dtypes(
        include="object"
    ).columns:


        for value in df[column].dropna():

            value = str(value)


            # Detect unwanted special characters

            if re.search(
                r"[^a-zA-Z0-9\s@._-]",
                value
            ):

                invalid_patterns += 1



    report["Invalid Patterns"] = invalid_patterns



    # -----------------------------
    # Data Quality Score
    # -----------------------------

    penalty = (
        missing_count * 2 +
        duplicate_count * 2 +
        outlier_count * 1 +
        invalid_patterns * 1
    )


    max_penalty = total_rows * 5


    score = 100 - (
        penalty / max_penalty * 100
    )


    if score < 0:
        score = 0



    report["Data Quality Score"] = round(
        score,
        2
    )



    # -----------------------------
    # AI Suggestions
    # -----------------------------

    suggestions = []


    if missing_count > 0:

        suggestions.append(
            "Handle missing values using imputation or removal."
        )


    if duplicate_count > 0:

        suggestions.append(
            "Remove duplicate records to improve accuracy."
        )


    if outlier_count > 0:

        suggestions.append(
            "Review numerical outliers before analysis."
        )


    if invalid_patterns > 0:

        suggestions.append(
            "Clean inconsistent text patterns."
        )


    if len(suggestions) == 0:

        suggestions.append(
            "Dataset quality is good. No major issues detected."
        )



    report["AI Suggestions"] = suggestions



    logger.info(
        "AI Validation Completed Successfully"
    )


    return report