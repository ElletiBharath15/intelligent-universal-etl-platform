import os
import sqlite3
from src.logger import logger


def load_data(df, file_name="dataset"):
    """
    Loads cleaned data into a SQLite database.

    Parameters:
        df (DataFrame): Cleaned dataset
        file_name (str): Name of the database file

    Returns:
        str: Database path
    """

    try:

        logger.info("========== LOAD PHASE STARTED ==========")

        # Create database folder if not exists
        os.makedirs("database", exist_ok=True)

        # Create dynamic database name
        db_path = f"database/{file_name}.db"

        # Connect to SQLite database
        connection = sqlite3.connect(db_path)

        # Dynamic table name
        table_name = "cleaned_data"

        # Load dataframe into database
        df.to_sql(
            table_name,
            connection,
            if_exists="replace",
            index=False
        )

        connection.close()

        logger.info("Data loaded into SQLite successfully.")

        print("✅ Data loaded successfully into SQLite database!")
        print(f"Database : {db_path}")
        print(f"Table    : {table_name}")

        logger.info("========== LOAD PHASE COMPLETED ==========")

        return db_path


    except Exception as e:

        logger.error(f"Database Error: {e}")
        print(f"❌ Error while loading data: {e}")

        return None