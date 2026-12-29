import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("outputs/Nassau_Candy_Cleaned.csv")

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# Create output folder
Path("outputs/eda").mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Sales Distribution
plt.figure(figsize=(10, 5))
sns.histplot(df["Sales"], bins=30, kde=True)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("outputs/eda/sales_distribution.png")
plt.show()

# 2. Gross Profit Distribution
plt.figure(figsize=(10, 5))
sns.histplot(df["Gross Profit"], bins=30, kde=True)
plt.title("Gross Profit Distribution")
plt.xlabel("Gross Profit")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("outputs/eda/profit_distribution.png")
plt.show()

# 3. Revenue by Division
division_sales = df.groupby("Division")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(9, 5))
sns.barplot(x=division_sales.index, y=division_sales.values)
plt.title("Total Revenue by Division")
plt.xlabel("Division")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("outputs/eda/revenue_by_division.png")
plt.show()

# 4. Profit by Division
division_profit = df.groupby("Division")["Gross Profit"].sum().sort_values(ascending=False)

plt.figure(figsize=(9, 5))
sns.barplot(x=division_profit.index, y=division_profit.values)
plt.title("Total Gross Profit by Division")
plt.xlabel("Division")
plt.ylabel("Gross Profit")
plt.tight_layout()
plt.savefig("outputs/eda/profit_by_division.png")
plt.show()

# 5. Monthly Revenue Trend
df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(14, 5))
sns.lineplot(x=monthly_sales.index, y=monthly_sales.values, marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/eda/monthly_revenue.png")
plt.show()

# 6. Revenue by Region
region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 5))
sns.barplot(x=region_sales.index, y=region_sales.values)
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("outputs/eda/revenue_by_region.png")
plt.show()

# 7. Cost vs Sales
plt.figure(figsize=(9, 6))
sns.scatterplot(data=df, x="Cost", y="Sales", hue="Division")
plt.title("Cost vs Sales by Division")
plt.tight_layout()
plt.savefig("outputs/eda/cost_vs_sales.png")
plt.show()

# 8. Division Summary
summary = df.groupby("Division").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Gross Profit", "sum"),
    Total_Cost=("Cost", "sum"),
    Total_Units=("Units", "sum"),
    Total_Orders=("Order ID", "nunique")
)

summary["Gross_Margin_Percent"] = (
    summary["Total_Profit"] / summary["Total_Sales"] * 100
)

print("\n========== DIVISION SUMMARY ==========")
print(summary.round(2))

print("\n========== OVERALL SUMMARY ==========")
print("Total Revenue:", round(df["Sales"].sum(), 2))
print("Total Gross Profit:", round(df["Gross Profit"].sum(), 2))
print("Total Cost:", round(df["Cost"].sum(), 2))
print("Total Units:", df["Units"].sum())

print("\nEDA COMPLETED SUCCESSFULLY!")