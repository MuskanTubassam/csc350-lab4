"""CSC350 Lab 4: Pandas hands-on
Name: Muskan Tubassam
Roll number: 24-UON-0349

Put sales.csv and sales_messy.csv in the SAME folder as this file.
Run after every task:  python lab4_pandas.py
Commit after every task (git add, git commit -m "Task N done").
"""
import numpy as np
import pandas as pd

print("pandas version:", pd.__version__)

# =====================================================================
# Task 1: Load and explore (2 marks)
# =====================================================================
print("\n=== Task 1 ===")

# 1a. Read sales.csv into a DataFrame called df. Print the first 5 rows.
import pandas as pd
df = pd.read_csv("sales.csv")
print(df.head(5))

# 1b. Print the shape and the list of column names.
print(df.shape)
print(list(df.columns))

# 1c. Print describe(), rounded to 1 decimal.
print(df.describe().loc[["mean", "max"]].round(1))

# 1d. Print how many DIFFERENT products there are. Hint: .nunique()
print(df["product"].nunique())

# =====================================================================
# Task 2: Select, filter, sort (2.5 marks)
# =====================================================================
print("\n=== Task 2 ===")

# 2a. Print only the product and qty columns, first 3 rows.
print(df[["product", "qty"]].head(3))

# 2b. Print the city of the row with label 3 (use loc).
print(df.loc[3, "city"])

# 2c. Print all orders from Lahore.
print(df[(df["city"] == "Lahore")])

# 2d. Print product, city and price of Electronics orders with
#     price above 1000. Hint: two conditions, & and brackets.
print(df[(df['category'] == 'Electronics') & (df['price'] > 1000)][['product', 'city', 'price']])

# 2e. Print the 3 orders with the largest qty (product and qty only).
print(df.nlargest(3, 'qty')[['product', 'qty']])

# =====================================================================
# Task 3: Analyse (3 marks)
# =====================================================================

print("\n=== Task 3 ===")

# 3a. Add revenue column = qty * price.
df["revenue"] = df["qty"] * df["price"]
total_revenue = df["revenue"].sum()
print(total_revenue)

# 3b. Total revenue for each category.
category_rev = df.groupby("category")["revenue"].sum()
print(category_rev)

# 3c. Total revenue for each city, largest first.
city_rev = df.groupby("city")["revenue"].sum().sort_values(ascending=False)
print(city_rev)

# 3d. Top 3 products by total qty sold.
top_qty = df.groupby("product")["qty"].sum().nlargest(3)
print(top_qty)

# 3e. Biggest order.
biggest_order = df.loc[df["revenue"].idxmax()]
print(biggest_order[["order_id", "product", "revenue"]])

# 3f. Add size column.
df["size"] = df["revenue"].apply(
    lambda x: "Big" if x >= 3000 else "Small"
)

size_count = df["size"].value_counts()
print(size_count)


# =====================================================================
# Task 4: Clean messy data (2.5 marks)
# =====================================================================

print("\n=== Task 4 ===")

# 4a. Read sales_messy(1).csv into m.
m = pd.read_csv("sales_messy (1).csv")

# Print missing values in each column.
print(m.isnull().sum())

# 4b. Remove duplicate rows.
m = m.drop_duplicates()

# 4c. Fix city names: remove extra spaces and use Title Case.
m["city"] = m["city"].str.strip().str.title()

# 4d. Convert qty to numbers.
# Anything that is not a number becomes NaN.
m["qty"] = pd.to_numeric(m["qty"], errors="coerce")

# 4e. Fill missing prices with median price.
median_price = m["price"].median()
m["price"] = m["price"].fillna(median_price)

# 4f. Drop rows that still have missing values.
m = m.dropna()

# Print cleaned DataFrame and its shape.
print(m)
print(m.shape)

# 4g. Save cleaned data without index.
m.to_csv("sales_clean.csv", index=False)

print("Sales data cleaned successfully!")