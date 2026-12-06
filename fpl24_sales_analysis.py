
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Read number of records
n = int(input())

records = []

# Read sales records
for i in range(n):
    product, category, quantity, price = input().split()

    records.append({
        "Product": product,
        "Category": category,
        "Quantity": int(quantity),
        "Unit Price": float(price)
    })

# Create DataFrame
df = pd.DataFrame(records)

# Calculate revenue for each record
df["Revenue"] = df["Quantity"] * df["Unit Price"]

# Calculate total revenue
total_revenue = df["Revenue"].sum()

# Group by product and calculate total revenue
product_revenue = df.groupby("Product")["Revenue"].sum()

# Identify highest revenue product
highest_revenue = product_revenue.max()
top_products = product_revenue[
    product_revenue == highest_revenue
].index

top_product = sorted(top_products)[0]

# Calculate category-wise revenue
category_report = (
    df.groupby("Category")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Category")
)

# Display results
print(f"Total Revenue: {total_revenue:.2f}")
print(f"Top Product: {top_product}")

print("Category-wise Revenue:")
for _, row in category_report.iterrows():
    print(f"{row['Category']}: {row['Revenue']:.2f}")

# Save category report
category_report["Revenue"] = category_report["Revenue"].map(
    lambda x: f"{x:.2f}"
)
category_report.to_csv("category_report.csv", index=False)

# Create Seaborn bar chart
plt.figure(figsize=(8, 5))
sns.barplot(
    data=category_report.assign(
        Revenue=category_report["Revenue"].astype(float)
),
    x="Category",
    y="Revenue"
)

plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()

# Save chart
plt.savefig("category_sales.png")
plt.close()
