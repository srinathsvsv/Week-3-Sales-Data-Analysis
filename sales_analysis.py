# Week 3 - Sales Data Analysis
# Using pandas for real-world data analysis
# Author: Srinath_S_V

import pandas as pd

#DAY 1
# Load CSV file
data = pd.read_csv("sales_data.csv")

#DAY 2
# --- Explore Dataset ---
print("Dataset Loaded Successfully\n")
print("First 5 rows of data:")
print(data.head(), "\n")

print("Number of rows and columns:", data.shape)
print("\nColumn names:", list(data.columns), "\n")


# DAY 3(Data Cleaning)
# --- Handle Missing Values ---
print("Missing values before cleaning:")
print(data.isnull().sum(), "\n")

data = data.dropna()     # remove rows with missing values
data = data.drop_duplicates()

print("Missing values after cleaning:")
print(data.isnull().sum(), "\n")

#DAY 4(Analyze Sales )
# --- Sales Calculations ---
total_sales = data["Total_Sales"].sum()
average_sales = data["Total_Sales"].mean()
max_sale = data["Total_Sales"].max()
min_sale = data["Total_Sales"].min()

# Best product
product_sales = data.groupby("Product")["Total_Sales"].sum()
best_product = product_sales.idxmax()

# Best region
region_sales = data.groupby("Region")["Total_Sales"].sum()
best_region = region_sales.idxmax()

#DAY 5( Create Report)
# --- Final Report Output ---
print("📊 SALES ANALYSIS REPORT")
print("-----------------------")
print(f"Total Revenue: ₹{total_sales:,.2f}")
print(f"Average Sale Amount: ₹{average_sales:,.2f}")
print(f"Highest Sale: ₹{max_sale:,.2f}")
print(f"Lowest Sale: ₹{min_sale:,.2f}\n")

print(f"Best Selling Product: {best_product}")
print(f"Top Performing Region: {best_region}")

print("\nAnalysis completed successfully.")
