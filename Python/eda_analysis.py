import pandas as pd
from pathlib import Path

# Find the current Python folder
current_folder = Path(__file__).resolve().parent

# Load cleaned dataset
file_path = current_folder / "cleaned_orders.csv"

df = pd.read_csv(file_path)

# Convert date column
df["order_purchase_timestamp"] = pd.to_datetime(
    df["order_purchase_timestamp"]
)

print("\nDATASET LOADED SUCCESSFULLY!")

print("\nFIRST 5 ROWS:")
print(df.head())

print("\nDATASET SHAPE:")
print(df.shape)

print("\nTOTAL ORDERS:")
print(df["order_id"].nunique())

print("\nTOTAL CUSTOMERS:")
print(df["customer_id"].nunique())

print("\nORDER STATUS:")
print(df["order_status"].value_counts())
# Calculate order status percentages

print("\nORDER STATUS PERCENTAGES:")

status_percentage = (
    df["order_status"].value_counts(normalize=True) * 100
)

print(status_percentage.round(2))
import matplotlib.pyplot as plt

# Count orders by status
status_counts = df["order_status"].value_counts()

# Create bar chart
plt.figure(figsize=(10, 6))

status_counts.plot(kind="bar")

plt.title("E-Commerce Orders by Status")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")

plt.xticks(rotation=45)

plt.tight_layout()

# Save chart
plt.savefig("order_status_chart.png")

# Display chart
plt.show()
# Monthly order analysis

df["year_month"] = (
    df["order_purchase_timestamp"].dt.to_period("M")
)

monthly_orders = df.groupby("year_month")["order_id"].count()

print("\nMONTHLY ORDERS:")
print(monthly_orders)

print("\nMONTH WITH HIGHEST ORDERS:")
print(monthly_orders.idxmax())

print("\nHIGHEST NUMBER OF ORDERS:")
print(monthly_orders.max())
# Monthly order trend chart

plt.figure(figsize=(12, 6))

monthly_orders.index = monthly_orders.index.astype(str)

monthly_orders.plot(kind="line", marker="o")

plt.title("Monthly E-Commerce Order Trends")
plt.xlabel("Month")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)

plt.grid(True)
plt.tight_layout()

plt.savefig("monthly_order_trends.png")

plt.show()
# Convert delivery date columns

df["order_delivered_customer_date"] = pd.to_datetime(
    df["order_delivered_customer_date"]
)

df["order_estimated_delivery_date"] = pd.to_datetime(
    df["order_estimated_delivery_date"]
)

# Select only delivered orders with both dates available

delivered = df[
    (df["order_status"] == "delivered") &
    (df["order_delivered_customer_date"].notna()) &
    (df["order_estimated_delivery_date"].notna())
].copy()

# Compare actual and estimated delivery dates

delivered["delivery_performance"] = delivered.apply(
    lambda row: "On Time"
    if row["order_delivered_customer_date"] <= row["order_estimated_delivery_date"]
    else "Late",
    axis=1
)

# Count delivery performance

performance = delivered["delivery_performance"].value_counts()

print("\nDELIVERY PERFORMANCE:")
print(performance)

# Calculate percentages

print("\nDELIVERY PERFORMANCE PERCENTAGES:")
print((performance / len(delivered) * 100).round(2))
# Delivery performance chart

plt.figure(figsize=(8, 5))

performance.plot(kind="bar")

plt.title("On-Time vs Late Deliveries")
plt.xlabel("Delivery Performance")
plt.ylabel("Number of Orders")

plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("delivery_performance.png")

plt.show()