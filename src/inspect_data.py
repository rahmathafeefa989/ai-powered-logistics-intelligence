
import pandas as pd

file_path = "data/raw/dataco_shipments.csv"

df = pd.read_csv(file_path, encoding="latin1")

print("Dataset shape:", df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())

print("\nFirst 5 rows:")
print(df.head())

print("Total rows:", len(df))
print("Unique orders:", df["Order Id"].nunique())

print("\nCountries:")
print(df["Order Country"].nunique())
print(df["Order Country"].value_counts().head(10))

print("\nDelivery status:")
print(df["Delivery Status"].value_counts())

print("\nShipping modes:")
print(df["Shipping Mode"].value_counts())

print("\nDate range:")
dates = pd.to_datetime(df["order date (DateOrders)"], errors="coerce")
print(dates.min(), "to", dates.max())