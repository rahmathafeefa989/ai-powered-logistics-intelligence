import pandas as pd

# Load shipment-level data
df = pd.read_csv("data/processed/shipments.csv")

# Exclude cancelled orders
df = df[
    ~df["delivery_status"].str.contains(
        "cancel",
        case=False,
        na=False
    )
].copy()

# Calculate performance by shipping mode
mode_performance = df.groupby("shipping_mode").agg(
    total_orders=("Order Id", "count"),
    late_orders=("delay_days", lambda x: (x > 0).sum()),
    late_rate=("delay_days", lambda x: (x > 0).mean() * 100),
    average_delay=("delay_days", lambda x: x[x > 0].mean())
).reset_index()

print("\n===== PERFORMANCE BY SHIPPING MODE =====")
print(mode_performance)

# Calculate performance by destination region
region_performance = df.groupby("destination_region").agg(
    total_orders=("Order Id", "count"),
    late_orders=("delay_days", lambda x: (x > 0).sum()),
    late_rate=("delay_days", lambda x: (x > 0).mean() * 100),
    average_delay=("delay_days", lambda x: x[x > 0].mean())
).reset_index()

# Sort regions from highest to lowest late rate
region_performance = region_performance.sort_values(
    by="late_rate",
    ascending=False
)

print("\n===== PERFORMANCE BY DESTINATION REGION =====")
print(region_performance.to_string(index=False))


# Flag shipping modes with unusually high late-shipment rates

overall_late_rate = 57.31
threshold = overall_late_rate + 10

mode_anomalies = mode_performance[
    mode_performance["late_rate"] > threshold
]

print("\n===== SHIPPING MODE ANOMALIES =====")
print("Overall late-shipment rate:", overall_late_rate)
print("Alert threshold:", threshold)
print(mode_anomalies.to_string(index=False))


# Save analysis results

mode_performance.to_csv(
    "data/processed/mode_performance.csv",
    index=False
)

region_performance.to_csv(
    "data/processed/region_performance.csv",
    index=False
)

mode_anomalies.to_csv(
    "data/processed/mode_anomalies.csv",
    index=False
)

print("\nAnalysis results saved successfully!")