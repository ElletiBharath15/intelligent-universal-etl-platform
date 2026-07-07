print("🔥 UNIVERSAL ETL SYSTEM STARTED")

from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data
from src.report import generate_report
from src.logger import logger
from src.analyzer import analyze_data
from src.ai_validator import validate_data
import os


def main():
    print("=" * 60)
    print("      INTELLIGENT UNIVERSAL ETL SYSTEM")
    print("=" * 60)

    # Get input file path
    file_path = input("\nEnter CSV/Excel file path: ").strip()

    # Check file exists
    if not os.path.exists(file_path):
        print("\n❌ File not found.")
        logger.error(f"File not found: {file_path}")
        return

    logger.info(f"Processing file : {file_path}")

    # ==========================
    # Extract
    # ==========================
    df = extract_data(file_path)

    if df is None:
        print("\n❌ Data extraction failed.")
        logger.error("Extraction failed.")
        return

    # Count duplicates before cleaning
    duplicate_count = df.duplicated().sum()

    # ==========================
    # Transform
    # ==========================
    cleaned_df = transform_data(df)
    quality_report = validate_data(df)

    analysis = analyze_data(df)

    load_data(df)
    # ==========================
    # Data Analysis
    # ==========================
    analysis = analyze_data(cleaned_df)
    print("\n" + "=" * 60)
    print("          DATASET ANALYSIS")
    print("=" * 60)

    print(f"Total Rows          : {analysis['Rows']}")
    print(f"Total Columns       : {analysis['Columns']}")
    print(f"Duplicate Rows      : {analysis['Duplicate Rows']}")
    print(f"Memory Usage        : {analysis['Memory Usage']} KB")

    print("\nNumeric Columns")
    print("----------------")
    print(analysis["Numeric Columns"])

    print("\nText Columns")
    print("-------------")
    print(analysis["Text Columns"])

    print("\nDate Columns")
    print("-------------")
    print(analysis["Date Columns"])

    print("\nMissing Values")
    print("--------------")
    print(analysis["Missing Values"])

    # ==========================
    # Load
    # ==========================
    output_file = load_data(cleaned_df)

    # ==========================
    # Report
    # ==========================
    generate_report(cleaned_df, duplicate_count)

    # ==========================
    # Display Summary
    # ==========================
    print("\n" + "=" * 60)
    print("ETL PROCESS COMPLETED SUCCESSFULLY")
    print("=" * 60)

    print(f"Input File           : {os.path.basename(file_path)}")
    print(f"Rows Processed       : {len(cleaned_df)}")
    print(f"Duplicate Removed    : {duplicate_count}")
    print(f"Columns              : {len(cleaned_df.columns)}")
    print(f"Output File          : {output_file}")

    print("\nPreview of Cleaned Dataset\n")
    print(cleaned_df.head())

    logger.info("Universal ETL completed successfully.")
    print("\n========== AI DATA QUALITY REPORT ==========")

    for key, value in quality_report.items():
        print(
            f"{key} : {value}"
        )


if __name__ == "__main__":
    main()