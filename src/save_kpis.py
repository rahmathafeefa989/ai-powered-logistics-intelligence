
import pandas as pd
import json

# Load shipment-level data
df = pd.read_csv("data/processed/shipments.csv")

# Identify cancelled orders
cancelled = df["delivery_status"].str.contains(
    "cancel",
    case=False,
    na=False
)

# Exclude cancelled orders
eligible = df[~cancelled].copy()

# Identify late and on-time orders
late = eligible["delay_days"] > 0
on_time = eligible["delay_days"] <= 0

# Calculate KPI values
kpis = {
    "total_orders": int(len(df)),
    "cancelled_orders": int(cancelled.sum()),
    "eligible_orders": int(len(eligible)),
    "late_orders": int(late.sum()),
    "on_time_orders": int(on_time.sum()),
    "late_shipment_rate": round(late.mean() * 100, 2),
    "on_time_shipment_rate": round(on_time.mean() * 100, 2),
    "average_delay_days": round(
        eligible.loc[late, "delay_days"].mean(), 2
    ),
    "average_shipping_days": round(
        eligible["actual_shipping_days"].mean(), 2
    )
}


# Save KPIs as JSON
with open("data/processed/kpis.json", "w") as file:
    json.dump(kpis, file, indent=4)

print("KPI results saved successfully!")