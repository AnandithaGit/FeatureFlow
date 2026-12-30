import pandas as pd
from pathlib import Path

# Locate the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Locate the raw dataset
DATA_PATH = BASE_DIR / "data" / "raw" / "Online Retail.xlsx"

# Read the Excel file
df = pd.read_excel(DATA_PATH)

# Display dataset information
print("\nDATASET LOADED SUCCESSFULLY!")

print("\nFirst 5 records:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nDataset information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated().sum())
