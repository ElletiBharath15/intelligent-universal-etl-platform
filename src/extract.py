import os
import pandas as pd
from src.logger import logger


def extract_data(file_path):
    """
    Extracts data from CSV or Excel files.

    Parameters:
        file_path (str): Path of the input file.

    Returns:
        pandas.DataFrame: Loaded dataset.
    """

    logger.info("========== EXTRACT PHASE STARTED ==========")

    try:

        # ----------------------------------------------------
        # Check whether file exists
        # ----------------------------------------------------
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        logger.info(f"Input File : {file_path}")

        # ----------------------------------------------------
        # Detect file extension
        # ----------------------------------------------------
        extension = os.path.splitext(file_path)[1].lower()

        logger.info(f"Detected File Type : {extension}")

        # ----------------------------------------------------
        # Read CSV
        # ----------------------------------------------------
        if extension == ".csv":
            df = pd.read_csv(file_path)

        # ----------------------------------------------------
        # Read Excel
        # ----------------------------------------------------
        elif extension in [".xlsx", ".xls"]:
            df = pd.read_excel(file_path)

        # ----------------------------------------------------
        # Unsupported file
        # ----------------------------------------------------
        else:
            raise ValueError(
                "Unsupported file format. Supported formats are CSV and Excel."
            )

        # ----------------------------------------------------
        # Extraction Successful
        # ----------------------------------------------------
        logger.info("Dataset loaded successfully.")

        print("\n✅ Dataset Loaded Successfully")
        print("-" * 40)
        print(f"File Name        : {os.path.basename(file_path)}")
        print(f"Rows             : {df.shape[0]}")
        print(f"Columns          : {df.shape[1]}")
        print(f"Memory Usage     : {round(df.memory_usage(deep=True).sum()/1024,2)} KB")
        print("-" * 40)

        logger.info(
            f"Rows : {df.shape[0]}, Columns : {df.shape[1]}"
        )

        logger.info("========== EXTRACT PHASE COMPLETED ==========")

        return df

    except FileNotFoundError as e:

        logger.error(e)
        print(f"\n❌ {e}")
        return None

    except ValueError as e:

        logger.error(e)
        print(f"\n❌ {e}")
        return None

    except Exception as e:

        logger.exception("Unexpected error occurred during extraction.")
        print(f"\n❌ Unexpected Error : {e}")
        return None