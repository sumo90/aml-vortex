from tools.loader import DatasetLoader
from tools.eda import EDAAnalyzer
loader = DatasetLoader()
eda = EDAAnalyzer()
dataset = loader.load_dataset("data/sample_transactions.csv")
df = dataset["data"]

print(eda.dataset_summary(df))
print()
print(eda.transaction_statistics(df))
print()
print(eda.missing_values(df).head())
print()
print(eda.correlation_matrix(df))