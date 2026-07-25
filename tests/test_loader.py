import pandas as pd
import tempfile
import os

from core.loader import DatasetLoader


def test_load_csv():

    df = pd.DataFrame({
        "customer_id": [1, 2],
        "amount": [100, 200]
    })

    with tempfile.NamedTemporaryFile(
        suffix=".csv",
        delete=False,
        mode="w",
        newline=""
    ) as f:

        df.to_csv(f.name, index=False)

        loader = DatasetLoader()

        loaded = loader.load_csv(f.name)

        assert not loaded.empty
        assert loaded.shape[0] == 2

    os.remove(f.name)