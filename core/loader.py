import pandas as pd
from pathlib import Path


class DatasetLoader:
    """
    Loads dataset from disk.
    """

    def load_csv(self, file_path):
        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(f"Dataset not found: {file_path}")

        if file_path.suffix.lower() != ".csv":
            raise ValueError("Only CSV files are supported.")

        return pd.read_csv(file_path)
    def load_dataset(self, file_path):
        return self.load_csv(file_path)