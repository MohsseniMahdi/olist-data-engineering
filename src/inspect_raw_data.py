
from pathlib import Path

import pandas as pd


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

# Source datasets
DATASETS = [
    "olist_customers_dataset.csv",
    "olist_geolocation_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
    "olist_orders_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "product_category_name_translation.csv",
]


def inspect_dataset(file_path: Path) -> None:
    """Inspect one CSV dataset without modifying the source file."""

    print("\n" + "=" * 80)
    print(f"Dataset: {file_path.name}")
    print("=" * 80)

    df = pd.read_csv(file_path, low_memory=False)

    # Basic information
    print(f"Rows: {df.shape[0]:,}")
    print(f"Columns: {df.shape[1]:,}")
    print(f"File size: {file_path.stat().st_size / (1024 ** 2):.2f} MB")
    print(f"Duplicate rows: {df.duplicated().sum():,}")

    # Column-level information
    print("\nColumn details:")
    column_info = pd.DataFrame({
        "Data Type": df.dtypes.astype(str),
        "Null Count": df.isnull().sum(),
        "Null Percentage": (df.isnull().mean() * 100).round(2),
        "Unique Values": df.nunique(),
    })

    print(column_info.to_string())

    print("\nMemory Usage:")
    print(f"{df.memory_usage(deep=True).sum() / (1024 ** 2):.2f} MB")


def main() -> None:
    """Inspect all available raw datasets."""

    print("OLIST DATASET INSPECTION")
    print(f"Raw data directory: {RAW_DATA_DIR}")

    for dataset_name in DATASETS:
        file_path = RAW_DATA_DIR / dataset_name

        if not file_path.exists():
            print(f"\nWARNING: File not found: {dataset_name}")
            continue

        inspect_dataset(file_path)

    print("\n" + "=" * 80)
    print("DATA INSPECTION COMPLETED")
    print("=" * 80)


if __name__ == "__main__":
    main()
