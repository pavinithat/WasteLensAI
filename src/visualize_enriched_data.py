import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv("data/enriched_waste_records.csv")

# Create output folder
os.makedirs("outputs", exist_ok=True)

# 1. Waste category distribution
category_counts = df["Category"].value_counts()

plt.figure(figsize=(9, 5))
category_counts.plot(kind="bar")
plt.title("Waste Category Distribution")
plt.xlabel("Waste Category")
plt.ylabel("Number of Records")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/category_distribution.png")
plt.show()

# 2. Average quantity by category
average_quantity = df.groupby("Category")["Quantity"].mean()

plt.figure(figsize=(9, 5))
average_quantity.plot(kind="bar")
plt.title("Average Waste Quantity by Category")
plt.xlabel("Waste Category")
plt.ylabel("Average Quantity")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/average_quantity.png")
plt.show()

# 3. Waste source distribution
source_counts = df["Source"].value_counts()

plt.figure(figsize=(8, 5))
source_counts.plot(kind="bar")
plt.title("Waste Source Distribution")
plt.xlabel("Source")
plt.ylabel("Number of Records")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/source_distribution.png")
plt.show()

# 4. Waste condition distribution
condition_counts = df["Condition"].value_counts()

plt.figure(figsize=(8, 5))
condition_counts.plot(kind="bar")
plt.title("Waste Condition Distribution")
plt.xlabel("Condition")
plt.ylabel("Number of Records")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/condition_distribution.png")
plt.show()

print("All visualizations created successfully!")