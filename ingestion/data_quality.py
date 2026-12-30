
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "Online Retail.xlsx"

df = pd.read_excel(DATA_PATH)

print("Cancelled invoices:")
print(df["InvoiceNo"].astype(str).str.startswith("C").sum())

print("\nNegative quantities:")
print((df["Quantity"] < 0).sum())

print("\nZero or negative prices:")
print((df["UnitPrice"] <= 0).sum())

print("\nUnique customers:")
print(df["CustomerID"].nunique())

print("\nUnique invoices:")
print(df["InvoiceNo"].nunique())


# Investigate overlap between anomalies

cancelled = df["InvoiceNo"].astype(str).str.startswith("C")
negative_qty = df["Quantity"] < 0

print("\n--- ANOMALY OVERLAP ---")

print("Cancelled AND negative quantity:",
      (cancelled & negative_qty).sum())

print("Cancelled BUT positive quantity:",
      (cancelled & ~negative_qty).sum())

print("Not cancelled BUT negative quantity:",
      (~cancelled & negative_qty).sum())

print("\nSample cancelled transactions:")
print(df[cancelled].head(5).to_string(index=False))

print("\nSample negative quantity transactions:")
print(df[negative_qty].head(5).to_string(index=False))

print("\n--- PRICE ANOMALIES ---")

cancelled = df["InvoiceNo"].astype(str).str.startswith("C")
bad_price = df["UnitPrice"] <= 0

print("Bad prices in cancelled invoices:",
      (cancelled & bad_price).sum())

print("Bad prices in normal invoices:",
      (~cancelled & bad_price).sum())

print("\n--- DUPLICATE SAMPLE ---")
print(df[df.duplicated(keep=False)].head(10).to_string(index=False))
