# Name: Ashutosh Jha
# Roll Number: ERP-10320
# Unit: 5
# Question: 5.1

import pandas as pd

data = [
    [1001, "2026-01-02", "North", "Food", "Rice", 5, 60],
    [1002, "2026-01-03", "South", "Clothing", "Shirt", 2, 500],
    [1003, "2026-01-04", "East", "Food", "Oil", 3, 150],
    [1004, "2026-01-05", "West", "Electronics", "Mouse", 4, 300],
    [1005, "2026-01-06", "North", "Clothing", "Jeans", 2, 900],
    [1006, "2026-01-07", "South", "Food", "Flour", 6, 45],
    [1007, "2026-01-08", "East", "Electronics", "Keyboard", 2, 700],
    [1008, "2026-01-09", "West", "Food", "Tea", 4, 120],
    [1009, "2026-01-10", "North", "Electronics", "Speaker", 1, 1500],
    [1010, "2026-01-11", "South", "Clothing", "Jacket", 1, 1200],
    [1011, "2026-01-12", "East", "Food", "Sugar", 5, 50],
    [1012, "2026-01-13", "West", "Electronics", "Webcam", 2, 1100],
    [1013, "2026-01-14", "North", "Food", "Coffee", 3, 250],
    [1014, "2026-01-15", "South", "Electronics", "Monitor", 1, 8000],
    [1015, "2026-01-16", "East", "Clothing", "Shoes", 2, 1400],
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)

# Add intentional missing values and two duplicate rows.
df.loc[2, "Units_Sold"] = None
df.loc[7, "Region"] = None
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("--- ORIGINAL DATA ---")
print(df)
df = df.drop_duplicates().copy()

df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

# Series arithmetic and index alignment.
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Total_Sales"] = units.mul(prices)

print("\n--- CLEANED DATA ---")
print(df)
print("\nUsing loc (North region):")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
print("\nUsing iloc (first five rows):")
print(df.iloc[:5])

print("\n--- GROUPED BY REGION ---")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- GROUPED BY CATEGORY ---")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe(include="all"))
df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
