import pandas as pd

from core.preprocessor import DataPreprocessor


def test_remove_duplicates():

    df = pd.DataFrame({
        "transaction_id": [1, 1],
        "customer_id": [1, 1],
        "amount": [100, 100],
        "timestamp": ["2024-01-01", "2024-01-01"]
    })

    processor = DataPreprocessor()

    cleaned, metadata = processor.clean_data(df)

    assert len(cleaned) == 1
    assert metadata["duplicates_removed"] == 1


def test_preprocess_amount():

    df = pd.DataFrame({

        "amount": ["100", "200"],
        "timestamp": ["2024-01-01", "2024-01-02"]

    })

    processor = DataPreprocessor()

    processed = processor.preprocess(df)

    assert processed["amount"].dtype.kind in ("f", "i")


def test_metadata():

    df = pd.DataFrame({
        "customer_id": [1, 2],
        "amount": [100, 200],
        "timestamp": pd.to_datetime([
            "2024-01-01",
            "2024-01-02"
        ])
    })

    processor = DataPreprocessor()

    metadata = {}

    metadata = processor.generate_metadata(
        df,
        metadata
    )

    assert metadata["rows"] == 2
    assert metadata["unique_customers"] == 2