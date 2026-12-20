# Name: Priya Jain
# Roll Number: 11030
# Unit: 5
# Question: 5.1

import pandas as pd
import numpy as np

# Creating sales dataset
data = {
    "Order_ID": range(101, 119),

    "Date": pd.date_range(
        start="2026-01-01",
        periods=18
    ),

    "Region": [
        "North", "South", "East", "West",
        "North", "South", "East", "West",
        "North", "South", "East", "West",
        "North", "South", "East", "West",
        "North", "South"
    ],

    "Category": [
        "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food"
    ],

    "Product": [
        "Laptop", "Shirt", "Rice", "Mobile",
        "Jeans", "Wheat", "Tablet", "Shoes",
        "Oil", "Laptop", "Shirt", "Rice",
        "Mobile", "Jeans", "Wheat", "Tablet",
        "Shoes", "Oil"
    ],

    "Units_Sold": [
        2, 5, 10, np.nan, 4, 8, 3, 6, 12,
        2, 7, 9, 5, np.nan, 11, 4, 6, 10
    ],

    "Unit_Price": [
        50000, 800, 100, 30000, np.nan, 60,
        25000, 1500, 120, 50000, 800, 100,
        30000, 1200, 60, 25000, 1500, np.nan
    ]
}

# Creating DataFrame
df = pd.DataFrame(data)

# Adding duplicate records
df = pd.concat(
    [df, df.iloc[[0, 1]]],
    ignore_index=True
)

print("========== ORIGINAL SALES DATA ==========")
print(df.to_string(index=False))

# Removing duplicates
df = df.drop_duplicates()

print("\n========== AFTER REMOVING DUPLICATES ==========")
print(df.to_string(index=False))

# Handling missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

df["Category"] = df["Category"].fillna(
    df["Category"].mode()[0]
)

df["Product"] = df["Product"].fillna(
    df["Product"].mode()[0]
)

# Calculating total sales
df["Total_Sales"] = (
    df["Units_Sold"] * df["Unit_Price"]
)

print("\n========== CLEANED SALES DATA ==========")
print(df.to_string(index=False))

# Filtering using loc
print("\n========== SALES ABOVE 10000 ==========")

print(
    df.loc[df["Total_Sales"] > 10000,
           ["Order_ID", "Product", "Total_Sales"]]
)

# Filtering using iloc
print("\n========== FIRST FIVE RECORDS ==========")
print(df.iloc[0:5])

# Region-wise summary
print("\n========== REGION WISE SALES ==========")

print(
    df.groupby("Region")["Total_Sales"].agg(
        ["sum", "mean", "count"]
    )
)

# Category-wise summary
print("\n========== CATEGORY WISE SALES ==========")

print(
    df.groupby("Category")["Total_Sales"].agg(
        ["sum", "mean", "count"]
    )
)

# Statistical description
print("\n========== STATISTICAL DESCRIPTION ==========")
print(df.describe())

# Saving cleaned data
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned data saved successfully!")