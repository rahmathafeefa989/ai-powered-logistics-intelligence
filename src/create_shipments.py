
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/clean_shipments.csv")


# Convert dates back to datetime after CSV loading
df["order date (DateOrders)"] = pd.to_datetime(
    df["order date (DateOrders)"]
)

df["shipping date (DateOrders)"] = pd.to_datetime(
    df["shipping date (DateOrders)"]
)


check_columns = [
    "order date (DateOrders)",
    "shipping date (DateOrders)",
    "Days for shipping (real)",
    "Days for shipment (scheduled)",
    "Delivery Status",
    "Shipping Mode",
    "Order Status"
]

consistency = df.groupby("Order Id")[check_columns].nunique()

inconsistent = consistency[
    consistency.gt(1).any(axis=1)
]

print("Orders with inconsistent information:", len(inconsistent))
print(inconsistent.head(10))


# Aggregate item-level records into one row per order
shipments = df.groupby("Order Id", as_index=False).agg(
    order_date=("order date (DateOrders)", "min"),
    shipping_date=("shipping date (DateOrders)", "max"),
    actual_shipping_days=("Days for shipping (real)", "max"),
    scheduled_shipping_days=("Days for shipment (scheduled)", "max"),
    delivery_status=("Delivery Status", "first"),
    shipping_mode=("Shipping Mode", "first"),
    destination_city=("Order City", "first"),
    destination_country=("Order Country", "first"),
    destination_region=("Order Region", "first"),
    order_status=("Order Status", "first"),
    sales=("Sales", "sum"),
    item_count=("Order Item Id", "nunique"),
    total_quantity=("Order Item Quantity", "sum")
)

# Calculate delivery delay
shipments["delay_days"] = (
    shipments["actual_shipping_days"]
    - shipments["scheduled_shipping_days"]
)

# Save order-level dataset
shipments.to_csv(
    "data/processed/shipments.csv",
    index=False
)

print("Shipment dataset created successfully!")
print("Original item records:", len(df))
print("Unique orders:", len(shipments))
print("Final columns:", shipments.columns.tolist())
print(shipments.head())
df.groupby("Order Id")["order date (DateOrders)"].nunique()


