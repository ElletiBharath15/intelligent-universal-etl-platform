from src.logger import logger


def generate_report(df, duplicate_removed=0):
    """
    Generates a dynamic dataset validation report.
    """

    print("\n========== DATA VALIDATION REPORT ==========")

    # Basic Information
    print(f"Total Records       : {len(df)}")
    print(f"Total Columns       : {len(df.columns)}")
    print(f"Duplicate Removed   : {duplicate_removed}")


    # Missing Values
    print("\nMissing Values")
    print("--------------------------------------------")

    missing = df.isnull().sum()

    if missing.sum() == 0:
        print("No missing values found.")
    else:
        for column, value in missing.items():
            if value > 0:
                print(f"{column:<20}: {value}")


    # Column Information
    print("\nColumn Information")
    print("--------------------------------------------")

    for column in df.columns:
        print(
            f"{column:<20} | "
            f"Type: {df[column].dtype} | "
            f"Unique: {df[column].nunique()}"
        )


    # Numeric Summary
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns


    if len(numeric_columns) > 0:

        print("\nNumeric Column Summary")
        print("--------------------------------------------")

        for column in numeric_columns:
            print(
                f"{column:<20} "
                f"Min: {df[column].min()} "
                f"Max: {df[column].max()}"
            )


    print("============================================")

    logger.info("Dynamic Data Validation Report Generated.")