import pandas as pd
from pathlib import Path

# Find the main project folder
project_folder = Path(__file__).resolve().parent.parent

# Locate the dataset
dataset_path = project_folder / "Dataset" / "olist_orders_dataset.csv"

# Load the dataset
df = pd.read_csv(dataset_path)

print("\nFIRST 5 ROWS:")
print(df.head())

print("\nDATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns)

print("\nDATASET INFORMATION:")
df.info()

print("\nSTATISTICAL SUMMARY:")
print(df.describe())

print("\nDATASET LOADED SUCCESSFULLY!")
print("\nMISSING VALUES IN EACH COLUMN:")
print(df.isnull().sum())

print("\nTOTAL MISSING VALUES:")
print(df.isnull().sum().sum())
# Check duplicate rows
print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

# Check duplicate order IDs
print("\nDUPLICATE ORDER IDs:")
print(df["order_id"].duplicated().sum())
# Convert date columns into datetime format

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    df[column] = pd.to_datetime(df[column])

print("\nUPDATED DATA TYPES:")
print(df.dtypes)

print("\nDATE CONVERSION COMPLETED!")
# Calculate delivery time in days

df["delivery_days"] = (
    df["order_delivered_customer_date"] -
    df["order_purchase_timestamp"]
).dt.days

print("\nDELIVERY TIME:")
print(df[["order_id", "delivery_days"]].head(10))

print("\nAVERAGE DELIVERY TIME:")
print(df["delivery_days"].mean())
# Save cleaned dataset

output_folder = project_folder / "Python"

output_file = output_folder / "cleaned_orders.csv"

df.to_csv(output_file, index=False)

print("\nCLEANED DATASET SAVED SUCCESSFULLY!")
print("File location:", output_file)
# Analyze missing values by order status

print("\nMISSING VALUES BY ORDER STATUS:")

print(
    df.groupby("order_status")[
        [
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date"
        ]
        .apply(lambda x: x.isnull().sum())
    ]
)

# Check missing values after processing

print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())
