import pandas as pd

from core.validator import DatasetValidator


def test_validate_required_columns():

    validator = DatasetValidator()

    df = pd.DataFrame({
        "transaction_id": [1],
        "customer_id": [101],
        "timestamp": ["2025-01-01"],
        "amount": [500],
        "country": ["India"],
        "transaction_type": ["TRANSFER"]
    })

    assert validator.validate_columns(df) is True


def test_missing_columns():

    validator = DatasetValidator()

    df = pd.DataFrame({
        "customer_id": [1],
        "amount": [100]
    })

    try:
        validator.validate_columns(df)
        assert False
    except ValueError:
        assert True