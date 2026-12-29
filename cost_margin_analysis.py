import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("outputs/Nassau_Candy_Cleaned.csv")

# Create output folder
Path("outputs/cost_margin_charts").mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

# Calculate product-level profitability
product = df.groupby(
    ["Product ID", "Product Name", "Division"]
).agg(
    Total_Revenue=("Sales", "sum"),
    Total_Profit=("Gross Profit", "sum"),
    Total_Cost=("Cost", "sum"),
    Total_Units=("Units", "sum")
).reset_index()

# Calculate gross margin and cost ratio
product["Gross_Margin_Percent"] = (
    product["Total_Profit"] / product["Total_Revenue"] * 100
)

product["Cost_Percent"] = (
    product["Total_Cost"] / product["Total_Revenue"] * 100
)

product["Profit_Per_Unit"] = (
    product["Total_Profit"] / product["Total_Units"]
)

# Identify products with lower margins
product["Margin_Risk"] = product["Gross_Margin_Percent"].apply(
    lambda x: "Low Margin" if x < 50 else "Acceptable Margin"
)

# Sort products by gross margin
product = product.sort_values("Gross_Margin_Percent")

# Save analysis
product.to_csv(
    "outputs/Cost_Margin_Diagnostics.csv",
    index=False
)

print("\n========== COST VS MARGIN DIAGNOSTICS ==========")
print(product.round(2).to_string(index=False))

print("\n========== MARGIN RISK SUMMARY ==========")
print(product["Margin_Risk"].value_counts())

# Chart 1: Cost vs Revenue
plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=product,
    x="Total_Revenue",
    y="Total_Cost",
    hue="Division",
    s=100
)
plt.title("Product Cost vs Revenue")
plt.tight_layout()
plt.savefig("outputs/cost_margin_charts/cost_vs_revenue.png")
plt.show()

# Chart 2: Gross Margin by Product
plt.figure(figsize=(12, 6))
sns.barplot(
    data=product,
    x="Product Name",
    y="Gross_Margin_Percent",
    hue="Division",
    dodge=False
)
plt.xticks(rotation=75, ha="right")
plt.title("Gross Margin Percentage by Product")
plt.ylabel("Gross Margin (%)")
plt.tight_layout()
plt.savefig("outputs/cost_margin_charts/product_gross_margin.png")
plt.show()

# Chart 3: Profit per Unit
plt.figure(figsize=(12, 6))
sns.barplot(
    data=product,
    x="Product Name",
    y="Profit_Per_Unit",
    hue="Division",
    dodge=False
)
plt.xticks(rotation=75, ha="right")
plt.title("Profit per Unit by Product")
plt.tight_layout()
plt.savefig("outputs/cost_margin_charts/profit_per_unit.png")
plt.show()

print("\nCost vs Margin Diagnostics completed successfully!")