# ==========================================
# PURCHASE ORDER & VENDOR ANALYSIS PROJECT
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ------------------------------------------
# CREATE DATASET
# ------------------------------------------

np.random.seed(42)

vendors = [
    "ABC Supplies",
    "Global Traders",
    "Prime Vendors",
    "Tech Source",
    "Elite Procurement"
]

categories = [
    "Electronics",
    "Office Supplies",
    "Furniture",
    "Packaging",
    "Machinery"
]

items = [
    "Laptop",
    "Printer",
    "Desk",
    "Box",
    "Motor"
]

regions = [
    "North",
    "South",
    "East",
    "West"
]

delivery_status = [
    "On Time",
    "Delayed"
]

n = 200

df = pd.DataFrame({
    "PO_ID": [f"PO{1000+i}" for i in range(n)],
    "Order_Date": pd.date_range("2024-01-01", periods=n),
    "Vendor": np.random.choice(vendors, n),
    "Category": np.random.choice(categories, n),
    "Item": np.random.choice(items, n),
    "Quantity": np.random.randint(1, 100, n),
    "Unit_Price": np.random.randint(100, 5000, n),
    "Lead_Time_Days": np.random.randint(1, 20, n),
    "Delivery_Status": np.random.choice(delivery_status, n, p=[0.8, 0.2]),
    "Region": np.random.choice(regions, n)
})

df["Total_Order_Value"] = df["Quantity"] * df["Unit_Price"]

# Save dataset
df.to_csv("purchase_orders_dataset.csv", index=False)

print("Dataset created successfully!")

# ==========================================
# DATA OVERVIEW
# ==========================================

print("\nFirst 5 Rows")
print(df.head())

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

# ==========================================
# CREATE MONTH COLUMN
# ==========================================

df["Month"] = df["Order_Date"].dt.to_period("M")

# ==========================================
# TOTAL PROCUREMENT SPEND
# ==========================================

total_spend = df["Total_Order_Value"].sum()

print("\nTotal Procurement Spend:")
print(round(total_spend, 2))

# ==========================================
# VENDOR ANALYSIS
# ==========================================

vendor_spend = (
    df.groupby("Vendor")["Total_Order_Value"]
    .sum()
    .sort_values(ascending=False)
)

print("\nVendor Spend")
print(vendor_spend)

# ==========================================
# CATEGORY ANALYSIS
# ==========================================

category_spend = (
    df.groupby("Category")["Total_Order_Value"]
    .sum()
    .sort_values(ascending=False)
)

print("\nCategory Spend")
print(category_spend)

# ==========================================
# REGION ANALYSIS
# ==========================================

region_spend = (
    df.groupby("Region")["Total_Order_Value"]
    .sum()
    .sort_values(ascending=False)
)

# ==========================================
# LEAD TIME ANALYSIS
# ==========================================

lead_time = (
    df.groupby("Vendor")["Lead_Time_Days"]
    .mean()
    .sort_values()
)

# ==========================================
# DELIVERY STATUS ANALYSIS
# ==========================================

delivery_analysis = df["Delivery_Status"].value_counts()

print("\nDelivery Status")
print(delivery_analysis)

# ==========================================
# MONTHLY SPEND
# ==========================================

monthly_spend = (
    df.groupby("Month")["Total_Order_Value"]
    .sum()
)

# ==========================================
# VISUALIZATION
# ==========================================

sns.set_style("whitegrid")

# Top Vendors
plt.figure(figsize=(10,5))
vendor_spend.plot(kind="bar")
plt.title("Vendor Wise Spend")
plt.ylabel("Spend")
plt.xticks(rotation=45)
plt.show()

# Category Spend
plt.figure(figsize=(8,5))
category_spend.plot(kind="bar")
plt.title("Category Wise Spend")
plt.ylabel("Spend")
plt.xticks(rotation=45)
plt.show()

# Region Spend
plt.figure(figsize=(8,5))
region_spend.plot(kind="bar")
plt.title("Region Wise Spend")
plt.ylabel("Spend")
plt.xticks(rotation=45)
plt.show()

# Delivery Status
plt.figure(figsize=(6,4))
sns.countplot(data=df, x="Delivery_Status")
plt.title("Delivery Status")
plt.show()

# Monthly Trend
monthly_spend.index = monthly_spend.index.astype(str)

plt.figure(figsize=(12,5))
plt.plot(monthly_spend.index,
         monthly_spend.values,
         marker="o")

plt.title("Monthly Procurement Spend Trend")
plt.xlabel("Month")
plt.ylabel("Spend")
plt.xticks(rotation=45)
plt.grid()
plt.show()

# Lead Time
plt.figure(figsize=(10,5))
lead_time.plot(kind="bar")
plt.title("Average Lead Time by Vendor")
plt.ylabel("Days")
plt.xticks(rotation=45)
plt.show()

# ==========================================
# BUSINESS INSIGHTS
# ==========================================

print("\n========== BUSINESS INSIGHTS ==========")

print("\nHighest Spending Vendor:")
print(vendor_spend.idxmax())

print("\nHighest Spending Category:")
print(category_spend.idxmax())

print("\nRegion with Highest Spend:")
print(region_spend.idxmax())

print("\nVendor with Lowest Lead Time:")
print(lead_time.idxmin())

print("\nAverage Order Value:")
print(round(df["Total_Order_Value"].mean(), 2))

print("\nAnalysis Completed Successfully!")