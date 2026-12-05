import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Find project folder
project_folder = Path(__file__).resolve().parent.parent

# Load cleaned orders dataset
file_path = project_folder / "Python" / "cleaned_orders.csv"
df = pd.read_csv(file_path)

# Convert date columns
df["order_delivered_customer_date"] = pd.to_datetime(
    df["order_delivered_customer_date"]
)
df["order_estimated_delivery_date"] = pd.to_datetime(
    df["order_estimated_delivery_date"]
)

# Select delivered orders with both dates available
delivered = df[
    (df["order_status"] == "delivered") &
    (df["order_delivered_customer_date"].notna()) &
    (df["order_estimated_delivery_date"].notna())
].copy()

# Calculate delivery delay in days
delivered["delay_days"] = (
    delivered["order_delivered_customer_date"] -
    delivered["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

# Classify orders
delivered["delivery_status"] = delivered["delay_days"].apply(
    lambda days: "On Time" if days <= 0 else "Late"
)

# Count delivery performance
delivery_counts = delivered["delivery_status"].value_counts()

print("\nDELIVERY PERFORMANCE ANALYSIS")
print("\nTotal delivered orders analyzed:", len(delivered))

print("\nDELIVERY STATUS:")
print(delivery_counts)

print("\nDELIVERY STATUS PERCENTAGES:")
print((delivery_counts / len(delivered) * 100).round(2))

print("\nAVERAGE DELIVERY DELAY (DAYS):")
print(round(delivered["delay_days"].clip(lower=0).mean(), 2))

# Create chart
plt.figure(figsize=(8, 5))
delivery_counts.plot(kind="bar")

plt.title("On-Time vs Late Deliveries")
plt.xlabel("Delivery Status")
plt.ylabel("Number of Orders")
plt.xticks(rotation=0)
plt.tight_layout()

# Save chart
chart_path = project_folder / "Dashboard_Screenshots" / "delivery_performance.png"
chart_path.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(chart_path)

plt.show()

print("\nDELIVERY ANALYSIS COMPLETED!")
print("Chart saved successfully!")