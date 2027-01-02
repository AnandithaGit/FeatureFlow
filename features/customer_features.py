
import pandas as pd
from pathlib import Path

# Locate project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load cleaned transactions
DATA_PATH = BASE_DIR / "data" / "processed" / "clean_transactions.csv"
df = pd.read_csv(DATA_PATH)

# Convert invoice date to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Define observation and prediction windows
observation_date = pd.Timestamp("2011-11-01")
label_end_date = observation_date + pd.Timedelta(days=30)

# Historical transactions: before observation date
history = df[df["InvoiceDate"] < observation_date].copy()

# Transactions in the next 30 days
future = df[
    (df["InvoiceDate"] >= observation_date) &
    (df["InvoiceDate"] < label_end_date)
].copy()

# Generate customer features
features = history.groupby("CustomerID").agg(
    Recency=("InvoiceDate", lambda x: (observation_date - x.max()).days),
    Frequency=("InvoiceNo", "nunique"),
    Monetary=("TotalPrice", "sum"),
    AvgQuantity=("Quantity", "mean"),
    ProductDiversity=("StockCode", "nunique")
).reset_index()

# Calculate average order value
features["AvgOrderValue"] = (
    features["Monetary"] / features["Frequency"]
)
# Add timestamp for Feast
features["event_timestamp"] = observation_date

# Generate repeat purchase labels
repeat_customers = future["CustomerID"].unique()

features["RepeatPurchase"] = (
    features["CustomerID"].isin(repeat_customers).astype(int)
)

# Save customer feature dataset
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "customer_features.csv"
features.to_csv(OUTPUT_PATH, index=False)
# Save Parquet version for Feast
PARQUET_PATH = BASE_DIR / "data" / "processed" / "customer_features.parquet"
features.to_parquet(PARQUET_PATH, index=False)

print("Parquet saved to:", PARQUET_PATH)

print("CUSTOMER FEATURE GENERATION COMPLETED!")
print("Total customers:", len(features))
print("\nFeature columns:")
print(features.columns.tolist())

print("\nRepeat purchase distribution:")
print(features["RepeatPurchase"].value_counts())

print("\nFirst 5 records:")
print(features.head())

print("\nSaved to:", OUTPUT_PATH)
