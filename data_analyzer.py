import pandas as pd

# Load dataset
file_path = "data/sales_data.csv"
df = pd.read_csv(file_path)

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Calculate Revenue
df["Revenue"] = df["Quantity"] * df["Price"]

print("\n===== DATASET PREVIEW =====")
print(df.head())

print("\n===== BUSINESS METRICS =====")

total_revenue = df["Revenue"].sum()
total_quantity = df["Quantity"].sum()
average_order_value = df["Revenue"].mean()

print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Total Quantity Sold: {total_quantity}")
print(f"Average Order Value: ₹{average_order_value:,.2f}")

# Best-selling product by quantity
product_sales = df.groupby("Product")["Quantity"].sum()
top_product = product_sales.idxmax()

print(f"Best-Selling Product: {top_product}")
print(f"Units Sold: {product_sales.max()}")

# Highest revenue product
product_revenue = df.groupby("Product")["Revenue"].sum()
top_revenue_product = product_revenue.idxmax()

print(f"Highest Revenue Product: {top_revenue_product}")
print(f"Revenue: ₹{product_revenue.max():,.2f}")

# Best region
region_revenue = df.groupby("Region")["Revenue"].sum()
best_region = region_revenue.idxmax()

print(f"Best Region: {best_region}")
print(f"Regional Revenue: ₹{region_revenue.max():,.2f}")

# Category performance
category_revenue = df.groupby("Category")["Revenue"].sum()

print("\n===== CATEGORY PERFORMANCE =====")
print(category_revenue)

# Monthly revenue
df["Month"] = df["Date"].dt.to_period("M")

monthly_revenue = df.groupby("Month")["Revenue"].sum()

print("\n===== MONTHLY REVENUE =====")
print(monthly_revenue)

# Missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

import matplotlib.pyplot as plt

# Create charts folder if needed
import os
os.makedirs("outputs/charts", exist_ok=True)

# Product revenue chart
product_revenue.sort_values(ascending=False).plot(kind="bar")
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("outputs/charts/product_revenue.png")
plt.close()

# Regional revenue chart
region_revenue.sort_values(ascending=False).plot(kind="bar")
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("outputs/charts/region_revenue.png")
plt.close()

# Monthly revenue chart
monthly_revenue.plot(kind="line", marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("outputs/charts/monthly_revenue.png")
plt.close()

print("\n===== CHARTS CREATED =====")
print("Product chart: outputs/charts/product_revenue.png")
print("Region chart: outputs/charts/region_revenue.png")
print("Monthly chart: outputs/charts/monthly_revenue.png")