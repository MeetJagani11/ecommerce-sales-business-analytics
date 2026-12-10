import pandas as pd
import numpy as np

df = pd.read_excel("ecommerce_sales_cleaned.xlsx")

print(df.head())
print(df.shape)
print(df.info())

########################################################################################################################################

# Dataset dimensions
print(df.shape)

# Column names
print(df.columns)

# Data types
print(df.dtypes)

# Statistical summary
print(df.describe())

# Missing values
print(df.isnull().sum())

# Duplicate order IDs
print(df["order_id"].duplicated().sum())

######################################################################################################################################

# Average sales
print(np.mean(df["sales"]))

# Median sales
print(np.median(df["sales"]))

# Standard deviation of sales
print(np.std(df["sales"]))

# Maximum and minimum sales
print(np.max(df["sales"]))
print(np.min(df["sales"]))

# Profit margin percentage
profit_margin = (df["profit"].sum() / df["sales"].sum()) * 100
print(round(profit_margin, 2))

##########################################################################################################################################

# Category-wise revenue
category_sales = df.groupby("category")["sales"].sum()
print(category_sales.sort_values(ascending=False))

# Region-wise profit
region_profit = df.groupby("region")["profit"].sum()
print(region_profit.sort_values(ascending=False))

# Monthly revenue
df["order_date"] = pd.to_datetime(df["order_date"], format="mixed", dayfirst=True)

monthly_sales = (
    df.groupby(df["order_date"].dt.to_period("M"))["sales"]
    .sum()
)
print(monthly_sales)

# Top 10 customers
top_customers = (
    df.groupby("customer_name")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
print(top_customers)

###########################################################################################################################################

# convert order_date to datetime format
df["order_date"] = pd.to_datetime(
    df["order_date"],
    format="%d-%m-%Y"
)

print(df["order_date"].dtype)

###########################################################################################################################################

# Practical Exercises:

# Sales statistics
print("Mean:", np.mean(df["sales"]))
print("Median:", np.median(df["sales"]))
print("Standard Deviation:", np.std(df["sales"]))

# Profit statistics
print("Average Profit:", np.mean(df["profit"]))
print("Maximum Profit:", np.max(df["profit"]))
print("Minimum Profit:", np.min(df["profit"]))

# Loss-making orders
loss_orders = np.sum(df["profit"] < 0)
print("Loss-making orders:", loss_orders)

# Profit margin
profit_margin = (
    np.sum(df["profit"]) / np.sum(df["sales"])
) * 100

print("Profit Margin:", round(profit_margin, 2), "%")

###########################################################################################################################################

# Category-wise revenue and profit
category_analysis = df.groupby("category").agg(
    total_revenue=("sales", "sum"),
    total_profit=("profit", "sum"),
    total_orders=("order_id", "count")
).sort_values(by="total_revenue", ascending=False)

print(category_analysis)

###########################################################################################################################################

# Region-wise performance
region_analysis = df.groupby("region").agg(
    revenue=("sales", "sum"),
    profit=("profit", "sum"),
    quantity=("quantity", "sum")
).sort_values(by="profit", ascending=False)

print(region_analysis)

###########################################################################################################################################

# Top 10 customers
top_customers = (
    df.groupby("customer_name")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_customers)

############################################################################################################################################

# Sales channel performance
channel_analysis = df.groupby("sales_channel").agg(
    revenue=("sales", "sum"),
    profit=("profit", "sum"),
    orders=("order_id", "count")
).sort_values(by="revenue", ascending=False)

print(channel_analysis)
