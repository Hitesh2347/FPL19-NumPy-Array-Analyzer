import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

records = []

for _ in range(n):
    label, sales = input().split()
    records.append([label, float(sales)])

df = pd.DataFrame(records, columns=["Label", "Sales"])

total_sales = df["Sales"].sum()
highest_index = df["Sales"].idxmax()
highest_label = df.loc[highest_index, "Label"]
highest_sales = df.loc[highest_index, "Sales"]

print(f"Total Sales: {total_sales:.2f}")
print(f"Highest Sales: {highest_label} ({highest_sales:.2f})")

# Matplotlib line chart
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# Seaborn bar chart
plt.figure(figsize=(8, 5))
sns.barplot(x=range(len(df)), y=df["Sales"], errorbar=None)
plt.xticks(range(len(df)), df["Label"])
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()
