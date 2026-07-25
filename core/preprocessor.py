import pandas as pd


class DataPreprocessor:
    """
    Cleans and preprocesses AML dataset.
    """

    def clean_data(self, df):

        metadata = {}

        original_rows = len(df)

        df = df.drop_duplicates()

        metadata["duplicates_removed"] = (
            original_rows - len(df)
        )

        df = df.dropna(
            subset=[
                "transaction_id",
                "customer_id",
                "timestamp",
                "amount"
            ]
        )

        if "country" in df.columns:
            df["country"] = (
                df["country"]
                .fillna("Unknown")
                .astype(str)
                .str.strip()
            )

        if "transaction_type" in df.columns:
            df["transaction_type"] = (
                df["transaction_type"]
                .astype(str)
                .str.strip()
            )

        df = df[df["amount"] >= 0]

        return df, metadata

    def preprocess(self, df):

        df["timestamp"] = pd.to_datetime(
            df["timestamp"],
            errors="coerce"
        )

        df = df.dropna(subset=["timestamp"])

        df["amount"] = pd.to_numeric(
            df["amount"],
            errors="coerce"
        )

        df = df.dropna(subset=["amount"])

        df = df.sort_values("timestamp")

        df.reset_index(drop=True, inplace=True)

        return df

    def generate_metadata(self, df, metadata):

        metadata.update({
            "rows": len(df),
            "columns": len(df.columns),
            "column_names": list(df.columns),
            "missing_values": int(df.isnull().sum().sum()),
            "unique_customers": df["customer_id"].nunique(),
            "average_transaction_amount": round(df["amount"].mean(), 2),
            "date_range": f"{df['timestamp'].min()} --> {df['timestamp'].max()}"
        })

        return metadata