
from pathlib import Path
import pandas as pd


# Locate the project directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Define input and output paths
INPUT_PATH = PROJECT_ROOT / "data" / "raw" / "online_retail_II.xlsx"
OUTPUT_PATH = PROJECT_ROOT / "data" / "processed" / "retail_combined.parquet"


def load_retail_data(file_path):
    """Load both worksheets from the original Excel workbook."""

    df_2009_2010 = pd.read_excel(
        file_path,
        sheet_name="Year 2009-2010"
    )

    df_2010_2011 = pd.read_excel(
        file_path,
        sheet_name="Year 2010-2011"
    )

    return df_2009_2010, df_2010_2011


def combine_retail_data(df_2009_2010, df_2010_2011):
    """Combine both datasets and standardize identifier columns."""

    df_retail = pd.concat(
        [df_2009_2010, df_2010_2011],
        ignore_index=True
    )

    df_retail["Invoice"] = df_retail["Invoice"].astype("string")
    df_retail["StockCode"] = df_retail["StockCode"].astype("string")
    df_retail["Description"] = df_retail["Description"].astype("string")

    return df_retail


def save_retail_data(df_retail, output_path):
    """Save the combined dataset in Parquet format."""

    output_path.parent.mkdir(parents=True, exist_ok=True)

    df_retail.to_parquet(
        output_path,
        index=False
    )

    print("Dataset successfully saved:", output_path)


def verify_retail_data(output_path):
    """Read the Parquet file and verify its structure."""

    df_check = pd.read_parquet(output_path)

    print("\nParquet verification:")
    print("Total rows:", len(df_check))
    print("Total columns:", len(df_check.columns))

    print("\nColumn data types:")
    print(df_check.dtypes)

    print("\nFirst five records:")
    print(df_check.head())

    return df_check


def main():
    print("Starting retail data ingestion...")

    df_2009_2010, df_2010_2011 = load_retail_data(INPUT_PATH)

    df_retail = combine_retail_data(
        df_2009_2010,
        df_2010_2011
    )

    print("\nCombined dataset:")
    print("Total rows:", len(df_retail))
    print("Total columns:", len(df_retail.columns))

    memory_usage = df_retail.memory_usage(deep=True).sum()
    memory_usage_mb = memory_usage / (1024 ** 2)

    print(f"Memory usage: {memory_usage_mb:.2f} MB")

    save_retail_data(df_retail, OUTPUT_PATH)

    verify_retail_data(OUTPUT_PATH)

    print("\nIngestion pipeline completed successfully.")


if __name__ == "__main__":
    main()