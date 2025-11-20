import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# 1. Load CSV File
# -------------------------------
# Change the filename if needed
df = pd.read_csv("E:\projects\ML\elevate lab\sales.csv")

print("\n============================")
print("FIRST 5 ROWS OF DATA")
print("============================")
print(df.head())

print("\n============================")
print("DATA INFO")
print("============================")
print(df.info())

print("\n============================")
print("SUMMARY STATISTICS")
print("============================")
print(df.describe())

# -------------------------------
# 2. Total Sales
# -------------------------------
total_sales = df["Sales"].sum()
print("\nTotal Sales:", total_sales)

# -------------------------------
# 3. Sales by Category
# -------------------------------
sales_by_category = df.groupby("Category")["Sales"].sum()
print("\nSales by Category:")
print(sales_by_category)

# Plot: Sales by Category
plt.figure(figsize=(8,5))
sales_by_category.plot(kind="bar")
plt.title("Sales by Category")
plt.ylabel("Total Sales")
plt.xlabel("Category")
plt.tight_layout()
plt.show()

# -------------------------------
# 4. Sales by Month (if Date exists)
# -------------------------------
if "Date" in df.columns:
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.month
    
    sales_by_month = df.groupby("Month")["Sales"].sum()
    print("\nSales by Month:")
    print(sales_by_month)
    
    # Plot: Monthly Sales
    plt.figure(figsize=(8,5))
    sales_by_month.plot(kind="line", marker="o")
    plt.title("Sales by Month")
    plt.ylabel("Sales")
    plt.xlabel("Month")
    plt.grid(True)
    plt.tight_layout()
    plt.show()
else:
    print("\nNo 'Date' column found. Skipping monthly sales analysis.")

# -------------------------------
# 5. Top 5 Best Selling Products
# -------------------------------
if "Product" in df.columns:
    top_products = df.groupby("Product")["Sales"].sum().nlargest(5)
    print("\nTop 5 Best-Selling Products:")
    print(top_products)

    # Plot: Top Products
    plt.figure(figsize=(8,5))
    top_products.plot(kind="bar", color="orange")
    plt.title("Top 5 Best-Selling Products")
    plt.ylabel("Sales")
    plt.xlabel("Product")
    plt.tight_layout()
    plt.show()
else:
    print("\nNo 'Product' column found. Skipping top product analysis.")

print("\nAnalysis Complete!")
