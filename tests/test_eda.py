import pandas as pd
from tools.eda import EDAAnalyzer


def sample_dataframe():
    return pd.DataFrame({
        "customer_id": [1, 2, 3],
        "amount": [100, 500, 200],
        "country": ["India", "USA", "India"],
        "transaction_type": [
            "TRANSFER",
            "PAYMENT",
            "TRANSFER"
        ],
        "timestamp": [
            "2024-01-01",
            "2024-01-02",
            "2024-01-03"
        ]
    })


def test_dataset_summary():

    analyzer = EDAAnalyzer()

    summary = analyzer.dataset_summary(sample_dataframe())

    assert summary["Rows"] == 3
    assert summary["Columns"] == 5
    assert summary["Unique Customers"] == 3


def test_missing_values():

    analyzer = EDAAnalyzer()

    missing = analyzer.missing_values(sample_dataframe())

    assert missing["Missing Values"].sum() == 0


def test_country_distribution():

    analyzer = EDAAnalyzer()

    result = analyzer.country_distribution(sample_dataframe())

    assert "India" in result["Transactions"].values
    assert result["count"].sum() == 3


def test_transaction_statistics():

    analyzer = EDAAnalyzer()

    stats = analyzer.transaction_statistics(sample_dataframe())

    assert stats["Total Transaction Volume"] == 800
    assert stats["Average Transaction"] == round(800 / 3, 2)
    assert stats["Maximum Transaction"] == 500
    assert stats["Minimum Transaction"] == 100