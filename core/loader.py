import pandas as pd
from core.loader import DatasetLoader
from pathlib import Path
from utils.constants import REQUIRED_COLUMNS
class DatasetLoader:
    """
    Handles loading, validation, cleaning and preprocessing
    of AML transaction datasets.
    """
    def __init__(self):
        self.metadata = {}
    # -------------------------------------------------------
    # Step 1 : Read CSV
    # -------------------------------------------------------
    def load_csv(self, file_path):
        """
        Reads CSV file into a DataFrame.
        """
        file_path = Path(file_path)
        if not file_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {file_path}"
            )
        if file_path.suffix.lower() != ".csv":
            raise ValueError(
                "Only CSV files are supported."
            )
        return pd.read_csv(file_path)
    # -------------------------------------------------------
    # Step 2 : Validate Required Columns
    # -------------------------------------------------------
    def validate_columns(self, df):
        """
        Checks whether all required columns exist.
        """
        missing = [
            column
            for column in REQUIRED_COLUMNS
            if column not in df.columns
        ]
        if missing:
            raise ValueError(
                f"Missing required columns: {missing}"
            )
        return df
    # -------------------------------------------------------
    # Step 3 : Clean Dataset
    # -------------------------------------------------------
    def clean_data(self, df):
        """
        Basic cleaning.
        """
        original_rows = len(df)
        # Remove duplicate rows
        df = df.drop_duplicates()
        duplicates_removed = original_rows - len(df)
        # Remove rows where important fields are missing
        df = df.dropna(
            subset=[
                "transaction_id",
                "customer_id",
                "timestamp",
                "amount"
            ]
        )
        # Fill missing country
        if "country" in df.columns:
            df["country"] = (
                df["country"]
                .fillna("Unknown")
                .astype(str)
                .str.strip()
            )

        # Clean transaction_type
        if "transaction_type" in df.columns:
            df["transaction_type"] = (
                df["transaction_type"]
                .astype(str)
                .str.strip()
            )
        # Remove negative amounts
        df = df[df["amount"] >= 0]
        self.metadata["duplicates_removed"] = duplicates_removed
        return df
    # -------------------------------------------------------
    # Step 4 : Preprocess
    # -------------------------------------------------------
    def preprocess(self, df):
        """
        Converts data types.
        """
        # Timestamp
        df["timestamp"] = pd.to_datetime(
            df["timestamp"],
            errors="coerce"
        )
        # Remove invalid timestamps
        df = df.dropna(subset=["timestamp"])
        # Amount
        df["amount"] = pd.to_numeric(
            df["amount"],
            errors="coerce"
        )
        df = df.dropna(subset=["amount"])
        # Sort by time
        df = df.sort_values("timestamp")
        df = df.reset_index(drop=True)
        return df
    # -------------------------------------------------------
    # Step 5 : Dataset Metadata
    # -------------------------------------------------------
    def generate_metadata(self, df):
        """
        Generates dataset summary.
        """
        self.metadata.update(
            {
                "rows": len(df),
                "columns": len(df.columns),
                "column_names": list(df.columns),
                "missing_values": int(df.isnull().sum().sum()),
                "unique_customers": (
                    df["customer_id"].nunique()
                    if "customer_id" in df.columns
                    else 0
                ),
                "average_transaction_amount": (
                    round(df["amount"].mean(), 2)
                    if "amount" in df.columns
                    else 0
                ),
                "date_range": (
                    f"{df['timestamp'].min()}  -->  {df['timestamp'].max()}"
                    if "timestamp" in df.columns
                    else "N/A"
                ),
            }
        )

        return self.metadata

    # -------------------------------------------------------
    # Public Function
    # -------------------------------------------------------
    def load_dataset(self, file_path):
        """
        Complete loading pipeline.
        """

        df = self.load_csv(file_path)

        self.validate_columns(df)

        df = self.clean_data(df)

        df = self.preprocess(df)

        metadata = self.generate_metadata(df)

        return {
            "data": df,
            "metadata": metadata
        }
# -------------------------------------------------------
# Testing
# -------------------------------------------------------
"""if __name__ == "__main__":

    loader = DatasetLoader()

    dataset = loader.load_dataset(
        "data/sample_transactions.csv"
    )

    print("\nDataset Loaded Successfully!\n")

    print(dataset["metadata"])

    print("\nFirst Five Rows\n")

    print(dataset["data"].head())"""