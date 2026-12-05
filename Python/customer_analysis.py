import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Find project folder
project_folder = Path(__file__).resolve().parent.parent

# Load review dataset
reviews = pd.read_csv(
    project_folder / "Dataset" / "olist_order_reviews_dataset.csv"
)

print("\nCUSTOMER REVIEW DATA LOADED!")

# Display first 5 rows
print("\nFIRST 5 REVIEWS:")
print(reviews.head())

# Total reviews
print("\nTOTAL CUSTOMER REVIEWS:")
print(len(reviews))

# Rating distribution
print("\nCUSTOMER RATING DISTRIBUTION:")
print(reviews["review_score"].value_counts().sort_index())

# Average rating
print("\nAVERAGE CUSTOMER RATING:")
print(round(reviews["review_score"].mean(), 2))

# Rating percentages
print("\nRATING PERCENTAGES:")
print(
    (reviews["review_score"].value_counts(normalize=True)
     .sort_index() * 100).round(2)
)

# Create rating chart
rating_counts = reviews["review_score"].value_counts().sort_index()

plt.figure(figsize=(8, 5))
rating_counts.plot(kind="bar")

plt.title("Customer Review Ratings")
plt.xlabel("Rating (1 to 5)")
plt.ylabel("Number of Reviews")

plt.xticks(rotation=0)
plt.tight_layout()

# Save chart
chart_path = (
    project_folder / "Dashboard_Screenshots" /
    "customer_ratings.png"
)

plt.savefig(chart_path)
plt.show()

print("\nCUSTOMER ANALYSIS COMPLETED!")