from src.logger import logger
import pandas as pd


def transform_data(df):
    """
    Cleans and transforms any structured dataset.
    """

    logger.info("Starting data transformation...")
    print("\n🔄 Starting data transformation...")

    # -----------------------------
    # Remove Duplicate Rows
    # -----------------------------
    duplicate_count = df.duplicated().sum()
    df = df.drop_duplicates()

    logger.info(f"{duplicate_count} duplicate row(s) removed.")

    # -----------------------------
    # Handle Missing Values
    # -----------------------------
    for column in df.columns:

        # Numeric Columns
        if pd.api.types.is_numeric_dtype(df[column]):

            missing = df[column].isnull().sum()

            if missing > 0:
                df[column] = df[column].fillna(df[column].mean())

            logger.info(
                f"{column} : {missing} missing value(s) handled."
            )

        # Text Columns
        else:

            missing = df[column].isnull().sum()

            df[column] = (
                df[column]
                .astype(str)
                .str.strip()
                .replace("nan", "Unknown")
                .replace("", "Unknown")
            )

            df[column] = df[column].fillna("Unknown")

            logger.info(
                f"{column} : {missing} missing value(s) handled."
            )

    # -----------------------------
    # Convert Float to Int
    # (Only if safe)
    # -----------------------------
    for column in df.columns:

        if pd.api.types.is_float_dtype(df[column]):

            if (df[column] % 1 == 0).all():

                df[column] = df[column].astype(int)

    logger.info("Datatype optimization completed.")

    print("✅ Data transformed successfully!")

    logger.info("Transformation completed.")

    return df