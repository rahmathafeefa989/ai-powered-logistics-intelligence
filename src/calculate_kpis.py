
import pandas as pd

# 1. Load shipment-level dataset
df = pd.read_csv("data/processed/shipments.csv")

# 2. Identify cancelled orders
cancelled = df["delivery_status"].str.contains(
    "cancel",
    case=False,
    na=False
)

# 3. Keep orders eligible for delivery performance analysis
delivered = df[~cancelled].copy()

# 4. Identify late and on-time orders
late = delivered["delay_days"] > 0
on_time = delivered["delay_days"] <= 0

# 5. Calculate KPIs
total_orders = len(df)
cancelled_orders = cancelled.sum()
eligible_orders = len(delivered)

late_orders = late.sum()
on_time_orders = on_time.sum()

late_delivery_rate = (late_orders / eligible_orders) * 100
on_time_delivery_rate = (on_time_orders / eligible_orders) * 100

average_delay = delivered.loc[
    late, "delay_days"
].mean()

average_shipping_days = delivered[
    "actual_shipping_days"
].mean()

# 6. Display results
print("\n===== LOGISTICS PERFORMANCE REPORT =====")

print("Total Orders:", total_orders)
print("Cancelled Orders:", cancelled_orders)
print("Eligible Orders:", eligible_orders)
print("Late Orders:", late_orders)
print("On-Time Orders:", on_time_orders)

print(f"Late Delivery Rate: {late_delivery_rate:.2f}%")
print(f"On-Time Delivery Rate: {on_time_delivery_rate:.2f}%")
print(f"Average Delay: {average_delay:.2f} days")
print(f"Average Shipping Duration: {average_shipping_days:.2f} days")


comparison = pd.crosstab(
    delivered["delivery_status"],
    delivered["delay_days"] > 0,
    rownames=["Recorded Delivery Status"],
    colnames=["Calculated as Late"]
)

print("\n===== DELIVERY STATUS VALIDATION =====")
print(comparison)