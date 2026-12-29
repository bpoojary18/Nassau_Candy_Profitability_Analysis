import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load product profitability results
df = pd.read_csv("outputs/Product_Level_Profitability.csv")

# Create folder
Path("outputs/product_charts").mkdir(
    parents=True, exist_ok=True
)

sns.set_theme(style="whitegrid")

# 1. Top 10 Products by Gross Profit
top_profit = df.nlargest(10, "Total_Profit")

plt.figure(figsize=(12, 7))
sns.barplot(
    data=top_profit,
    x="Total_Profit",
    y="Product Name"
)
plt.title("Top 10 Products by Gross Profit")
plt.xlabel("Total Gross Profit")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("outputs/product_charts/top_profit.png")
plt.show()

# 2. Top 10 Products by Gross Margin
top_margin = df.nlargest(10, "Gross_Margin_Percent")

plt.figure(figsize=(12, 7))
sns.barplot(
    data=top_margin,
    x="Gross_Margin_Percent",
    y="Product Name"
)
plt.title("Top 10 Products by Gross Margin")
plt.xlabel("Gross Margin (%)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("outputs/product_charts/top_margin.png")
plt.show()

# 3. Revenue vs Gross Profit
plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=df,
    x="Total_Sales",
    y="Total_Profit",
    hue="Division",
    s=100
)
plt.title("Product Revenue vs Gross Profit")
plt.xlabel("Total Sales")
plt.ylabel("Total Gross Profit")
plt.tight_layout()
plt.savefig("outputs/product_charts/revenue_vs_profit.png")
plt.show()

# 4. Product Performance Categories
plt.figure(figsize=(9, 6))
sns.countplot(
    data=df,
    x="Performance_Category"
)
plt.title("Product Performance Categories")
plt.xlabel("Performance Category")
plt.ylabel("Number of Products")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("outputs/product_charts/performance_categories.png")
plt.show()

print("\nProduct profitability visualizations completed!")