import pandas as pd
from pathlib import Path

# Find project folder
project_folder = Path(__file__).resolve().parent.parent

# Dataset folder
dataset_folder = project_folder / "Dataset"

# Load datasets
items = pd.read_csv(dataset_folder / "olist_order_items_dataset.csv")

products = pd.read_csv(dataset_folder / "olist_products_dataset.csv")

translation = pd.read_csv(
    dataset_folder / "product_category_name_translation.csv"
)

print("\nDATASETS LOADED SUCCESSFULLY!")

# Merge order items with products
merged = pd.merge(
    items,
    products,
    on="product_id",
    how="left"
)

# Merge English category names
merged = pd.merge(
    merged,
    translation,
    on="product_category_name",
    how="left"
)

# Use translated category names
merged["category"] = merged[
    "product_category_name_english"
].fillna(merged["product_category_name"])

# Total products sold
print("\nTOTAL PRODUCTS SOLD:")
print(len(items))

# Total product categories
print("\nTOTAL PRODUCT CATEGORIES:")
print(merged["category"].nunique())

# Revenue by category
category_sales = (
    merged.groupby("category")["price"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTOP 10 PRODUCT CATEGORIES BY REVENUE:")
print(category_sales.head(10))

print("\nHIGHEST REVENUE CATEGORY:")
print(category_sales.idxmax())

print("\nHIGHEST CATEGORY REVENUE:")
print(round(category_sales.max(), 2))
import matplotlib.pyplot as plt

# Select top 10 categories
top_10 = category_sales.head(10)

# Create chart
plt.figure(figsize=(12, 6))

top_10.sort_values().plot(kind="barh")

plt.title("Top 10 Product Categories by Revenue")
plt.xlabel("Revenue (Brazilian R$)")
plt.ylabel("Product Category")

plt.tight_layout()

# Save chart
chart_path = project_folder / "Dashboard_Screenshots" / "top_10_categories.png"

plt.savefig(chart_path)

plt.show()

print("\nCHART SAVED SUCCESSFULLY!")