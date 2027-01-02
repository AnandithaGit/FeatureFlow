
import pandas as pd
from pathlib import Path

# Locate project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load raw dataset
DATA_PATH = BASE_DIR / "data" / "raw" / "Online Retail.xlsx"
df = pd.read_excel(DATA_PATH)

print("Original records:", len(df))

# 1. Remove exact duplicate rows
df = df.drop_duplicates()

# 2. Remove cancelled invoices
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

# 3. Keep positive purchase quantities
df = df[df["Quantity"] > 0]

# 4. Keep valid prices
df = df[df["UnitPrice"] > 0]

# 5. Remove records without customer IDs
df = df.dropna(subset=["CustomerID"])

# 6. Calculate transaction value
df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

# 7. Convert CustomerID into an identifier
df["CustomerID"] = df["CustomerID"].astype(int).astype(str)

# Save cleaned dataset
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "clean_transactions.csv"
df.to_csv(OUTPUT_PATH, index=False)

print("\nCLEANING COMPLETED!")
print("Remaining records:", len(df))
print("Unique customers:", df["CustomerID"].nunique())
print("Saved to:", OUTPUT_PATH)
