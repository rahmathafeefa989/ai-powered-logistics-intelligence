
import pandas as pd

# 1. Load raw dataset
df = pd.read_csv(
    "data/raw/dataco_shipments.csv",
    encoding="latin1"
)

print("Original shape:", df.shape)

# 2. Remove sensitive customer information
sensitive_columns = [
    "Customer Email",
    "Customer Fname",
    "Customer Lname",
    "Customer Password",
    "Customer Street",
    "Customer Zipcode"
]

df = df.drop(columns=sensitive_columns, errors="ignore")

# 3. Remove unnecessary columns
unnecessary_columns = [
    "Product Description",
    "Product Image"
]

df = df.drop(columns=unnecessary_columns, errors="ignore")

# 4. Convert date columns
date_columns = [
    "order date (DateOrders)",
    "shipping date (DateOrders)"
]

for column in date_columns:
    df[column] = pd.to_datetime(
        df[column],
        errors="coerce"
    )

# 5. Check duplicates
print("Duplicate rows:", df.duplicated().sum())

# 6. Check missing values
print("\nMissing values:")
print(df.isnull().sum()[df.isnull().sum() > 0])

df = df.drop(columns=["Order Zipcode"])

# 7. Save cleaned dataset
df.to_csv(
    "data/processed/clean_shipments.csv",
    index=False
)

print("\nCleaned shape:", df.shape)
print("Cleaned dataset saved successfully!")

print(df.columns[df.isnull().any()].tolist())