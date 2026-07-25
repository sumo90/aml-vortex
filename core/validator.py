from utils.constants import REQUIRED_COLUMNS


class DatasetValidator:
    """
    Validates AML dataset.
    """

    def validate_columns(self, df):
        missing = [
            col for col in REQUIRED_COLUMNS
            if col not in df.columns
        ]

        if missing:
            raise ValueError(
                f"Missing required columns: {missing}"
            )

        return True