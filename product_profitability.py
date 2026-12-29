import pandas as pd
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("outputs/Nassau_Candy_Cleaned.csv")

# Create output folder
Path("outputs").mkdir(exist_ok=True)

# Calculate product-level profitability
product_summary = df.groupby(
    ["Product ID", "Product Name", "Division"]
).agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Gross Profit", "sum"),
    Total_Cost=("Cost", "sum"),
    Total_Units=("Units", "sum"),
    Total_Orders=("Order ID", "nunique")
).reset_index()

# Calculate profitability metrics
product_summary["Gross_Margin_Percent"] = (
    product_summary["Total_Profit"] /
    product_summary["Total_Sales"] * 100
)

product_summary["Profit_Per_Unit"] = (
    product_summary["Total_Profit"] /
    product_summary["Total_Units"]
)

# Calculate revenue and profit contribution
total_revenue = product_summary["Total_Sales"].sum()
total_profit = product_summary["Total_Profit"].sum()

product_summary["Revenue_Contribution_Percent"] = (
    product_summary["Total_Sales"] / total_revenue * 100
)

product_summary["Profit_Contribution_Percent"] = (
    product_summary["Total_Profit"] / total_profit * 100
)

# Calculate overall gross margin
overall_margin = total_profit / total_revenue * 100

# Identify high-sales, low-margin products
median_sales = product_summary["Total_Sales"].median()

product_summary["Performance_Category"] = "Other Products"

product_summary.loc[
    (product_summary["Total_Sales"] >= median_sales) &
    (product_summary["Gross_Margin_Percent"] < overall_margin),
    "Performance_Category"
] = "High Sales - Low Margin"

product_summary.loc[
    (product_summary["Total_Sales"] >= median_sales) &
    (product_summary["Gross_Margin_Percent"] >= overall_margin),
    "Performance_Category"
] = "High Sales - High Margin"

# Rank products
product_summary["Profit_Rank"] = (
    product_summary["Total_Profit"]
    .rank(method="dense", ascending=False)
)

product_summary["Margin_Rank"] = (
    product_summary["Gross_Margin_Percent"]
    .rank(method="dense", ascending=False)
)

# Sort by total profit
product_summary = product_summary.sort_values(
    by="Total_Profit", ascending=False
)

# Save results
product_summary.to_csv(
    "outputs/Product_Level_Profitability.csv",
    index=False
)

# Display top 10 products by profit
print("\n========== TOP 10 PRODUCTS BY PROFIT ==========")

print(
    product_summary[
        ["Product Name", "Total_Sales",
         "Total_Profit", "Gross_Margin_Percent"]
    ].head(10).round(2).to_string(index=False)
)

# Display top 10 products by margin
print("\n========== TOP 10 PRODUCTS BY MARGIN ==========")

top_margin = product_summary.sort_values(
    by="Gross_Margin_Percent", ascending=False
)

print(
    top_margin[
        ["Product Name", "Total_Sales",
         "Total_Profit", "Gross_Margin_Percent"]
    ].head(10).round(2).to_string(index=False)
)

# Display performance categories
print("\n========== PRODUCT PERFORMANCE CATEGORIES ==========")

print(
    product_summary["Performance_Category"]
    .value_counts()
)

print("\n========== PRODUCT ANALYSIS SUMMARY ==========")
print("Total Products:", len(product_summary))
print("Overall Gross Margin:", round(overall_margin, 2), "%")

print("\nProduct profitability analysis completed successfully!")
print("Results saved in outputs/Product_Level_Profitability.csv")