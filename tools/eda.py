import pandas as pd
class EDAAnalyzer:
    """
    Performs Exploratory Data Analysis (EDA) on AML transaction datasets.
    """
    # ---------------------------------------------------
    # Dataset Summary
    # ---------------------------------------------------
    def dataset_summary(self, df):
        """
        Returns a summary of the dataset.
        """
        summary = {
            "Rows": len(df),
            "Columns": len(df.columns),
            "Column Names": list(df.columns),
            "Unique Customers": (
                df["customer_id"].nunique()
                if "customer_id" in df.columns
                else "N/A"
            ),
            "Average Transaction Amount": (
                round(df["amount"].mean(), 2)
                if "amount" in df.columns
                else "N/A"
            ),
            "Minimum Amount": (
                df["amount"].min()
                if "amount" in df.columns
                else "N/A"
            ),
            "Maximum Amount": (
                df["amount"].max()
                if "amount" in df.columns
                else "N/A"
            ),
            "Date Range": (
                f"{df['timestamp'].min()}  -->  {df['timestamp'].max()}"
                if "timestamp" in df.columns
                else "N/A"
            )
        }
        return summary
    # ---------------------------------------------------
    # Missing Values
    # ---------------------------------------------------
    def missing_values(self, df):
        """
        Returns missing value statistics.
        """
        missing = pd.DataFrame({
            "Column": df.columns,
            "Missing Values": df.isnull().sum().values,
            "Percentage": (
                (df.isnull().sum() / len(df)) * 100
            ).round(2).values
        })
        return missing
    # ---------------------------------------------------
    # Numerical Summary
    # ---------------------------------------------------
    def numerical_summary(self, df):
        """
        Returns descriptive statistics for numerical columns.
        """
        return df.describe()
    # ---------------------------------------------------
    # Categorical Summary
    # ---------------------------------------------------
    def categorical_summary(self, df):
        """
        Returns statistics for categorical columns.
        """
        categorical_columns = df.select_dtypes(
            include=["object"]
        ).columns
        summary = []
        for column in categorical_columns:
            summary.append({
                "Column": column,
                "Unique Values": df[column].nunique(),
                "Most Frequent": df[column].mode()[0]
                if not df[column].mode().empty
                else "N/A",
                "Frequency": df[column].value_counts().iloc[0]
                if not df[column].value_counts().empty
                else 0
            })
        return pd.DataFrame(summary)
    # ---------------------------------------------------
    # Transaction Statistics
    # ---------------------------------------------------
    def transaction_statistics(self, df):
        """
        Returns AML-specific transaction statistics.
        """
        if "amount" not in df.columns:
            return {}
        stats = {
            "Total Transaction Volume":
                round(df["amount"].sum(), 2),
            "Average Transaction":
                round(df["amount"].mean(), 2),
            "Median Transaction":
                round(df["amount"].median(), 2),
            "Maximum Transaction":
                round(df["amount"].max(), 2),
            "Minimum Transaction":
                round(df["amount"].min(), 2),
            "Standard Deviation":
                round(df["amount"].std(), 2)
        }
        return stats
    # ---------------------------------------------------
    # Country Distribution
    # ---------------------------------------------------
    def country_distribution(self, df):
        """
        Returns transaction count by country.
        """
        if "country" not in df.columns:
            return pd.DataFrame()
        return (
            df["country"]
            .value_counts()
            .reset_index()
            .rename(
                columns={
                    "index": "Country",
                    "country": "Transactions"
                }
            )
        )

    # ---------------------------------------------------
    # Transaction Type Distribution
    # ---------------------------------------------------
    def transaction_type_distribution(self, df):
        """
        Returns transaction count by transaction type.
        """

        if "transaction_type" not in df.columns:
            return pd.DataFrame()

        return (
            df["transaction_type"]
            .value_counts()
            .reset_index()
            .rename(
                columns={
                    "index": "Transaction Type",
                    "transaction_type": "Count"
                }
            )
        )

    # ---------------------------------------------------
    # Correlation Matrix
    # ---------------------------------------------------
    def correlation_matrix(self, df):
        """
        Returns correlation matrix for numerical columns.
        """

        numeric_df = df.select_dtypes(include="number")

        if numeric_df.empty:
            return pd.DataFrame()

        return numeric_df.corr()

    # ---------------------------------------------------
    # Detect Outliers
    # ---------------------------------------------------
    def detect_outliers(self, df):
        """
        Detects outliers using IQR.
        """

        if "amount" not in df.columns:
            return pd.DataFrame()

        q1 = df["amount"].quantile(0.25)
        q3 = df["amount"].quantile(0.75)

        iqr = q3 - q1

        lower = q1 - (1.5 * iqr)
        upper = q3 + (1.5 * iqr)

        outliers = df[
            (df["amount"] < lower) |
            (df["amount"] > upper)
        ]

        return outliers