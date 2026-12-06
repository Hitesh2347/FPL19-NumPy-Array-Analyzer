import pandas as pd

n = int(input())

records = []

for _ in range(n):
    category, value = input().split()
    records.append([category, value])

df = pd.DataFrame(records, columns=["Category", "Value"])

df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

missing_count = df["Value"].isna().sum()

category_means = df.groupby("Category")["Value"].transform("mean")

df["Value"] = df["Value"].fillna(category_means)

print("Missing values filled:", missing_count)
print("Category averages:")

averages = df.groupby("Category")["Value"].mean()

for category, average in averages.sort_index().items():
    print(f"{category}: {average:.2f}")

df.to_csv("cleaned_data.csv", index=False)
