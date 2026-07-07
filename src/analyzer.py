from src.logger import logger
import pandas as pd


def analyze_data(df):
    """
    Analyze any dataset and return useful metadata.
    """

    logger.info("========== ANALYSIS PHASE STARTED ==========")

    analysis = {}

    # -----------------------------------------
    # Basic Information
    # -----------------------------------------
    analysis["Rows"] = df.shape[0]
    analysis["Columns"] = df.shape[1]
    analysis["Column Names"] = list(df.columns)

    # -----------------------------------------
    # Missing Values
    # -----------------------------------------
    analysis["Missing Values"] = df.isnull().sum()

    # -----------------------------------------
    # Duplicate Rows
    # -----------------------------------------
    analysis["Duplicate Rows"] = df.duplicated().sum()

    # -----------------------------------------
    # Data Types
    # -----------------------------------------
    analysis["Data Types"] = df.dtypes

    # -----------------------------------------
    # Numeric Columns
    # -----------------------------------------
    analysis["Numeric Columns"] = list(
        df.select_dtypes(include=["number"]).columns
    )

    # -----------------------------------------
    # Text Columns
    # -----------------------------------------
    analysis["Text Columns"] = list(
        df.select_dtypes(include=["object"]).columns
    )

    # -----------------------------------------
    # Date Columns
    # -----------------------------------------
    analysis["Date Columns"] = list(
        df.select_dtypes(include=["datetime"]).columns
    )

    # -----------------------------------------
    # Memory Usage
    # -----------------------------------------
    analysis["Memory Usage"] = round(
        df.memory_usage(deep=True).sum() / 1024,
        2,
    )
    # Total Missing Values
    analysis["Total Missing"] = df.isnull().sum().sum()

    # Unique Values
    analysis["Unique Values"] = df.nunique().to_dict()

    # Column Count by Type
    analysis["Numeric Count"] = len(analysis["Numeric Columns"])
    analysis["Text Count"] = len(analysis["Text Columns"])
    analysis["Date Count"] = len(analysis["Date Columns"])

    logger.info("Dataset analysis completed.")

    return analysis