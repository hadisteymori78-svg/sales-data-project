import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
plt.style.use("ggplot")
# Load the sales dataset
df = pd.read_csv("sales.csv", encoding="utf-8-sig")

print("------HEAD--------")
print(df.head())
print("-------INFO-------")
print(df.info())
print("------MIAAING VALUES-----")
print(df.describe())
print("------ISNUll------")
print(df.isnull().sum())
# Convert columns to the correct data types
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
# Remove commas from Price and convert to numeric
df["Price"] = df["Price"].astype(str).str.replace(",", "", regex=False)
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
# Convert Quantity to numeric
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

df = df.dropna()
print(df.shape)
df["Total_Sales"] = df["Price"] * df["Quantity"]
df["Final_Sales"] = df["Total_Sales"] - (df["Total_Sales"]*df["Discount"]/100)

top_products = df.groupby(
    "Product")["Final_Sales"].sum().sort_values(ascending=False)
result = top_products.head()
print("\n------TOP PRODUCTS------")
print(result)
# Find top-selling cities
top_cities = (
    df.groupby("City")["Final_Sales"].sum().sort_values(ascending=False)

)
print("\n------TOP CITIES---------")
print(top_cities)
# Calculate total revenue
Total_revenue = df["Final_Sales"].sum()
print("/n------TOTAL REVENUE-------")
print(Total_revenue)
# Find the best-selling categories
top_categories = (df.groupby("Category")[
                  "Final_Sales"].sum().sort_values(ascending=False))
print("/n-----TOP CATEGORIES----")
print(top_categories)
average_order = df["Final_Sales"].mean()
# Calculate the average order value
print("\n----- AVERAGE ORDER VALUE -----")
print(round(average_order, 2))
# Visualize the top-selling products
top_products.plot(kind="barh", figsize=(8, 5))
plt.title("Top Selling Products")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.xticks(rotation=0)
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

df["Month"] = df["Date"].dt.to_period("M")

monthly_revenue = (
    df.groupby("Month")["Final_Sales"]
      .sum()
)

print(monthly_revenue)
