import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("outputs/Nassau_Candy_Cleaned.csv")

# Create output folder
Path("outputs/division_charts").mkdir(
    parents=True, exist_ok=True
)

sns.set_theme(style="whitegrid")

# Division-level aggregation
division = df.groupby("Division").agg(
    Total_Revenue=("Sales", "sum"),
    Total_Profit=("Gross Profit", "sum"),
    Total_Cost=("Cost", "sum"),
    Total_Units=("Units", "sum"),
    Total_Orders=("Order ID", "nunique"),
    Product_Count=("Product ID", "nunique")
).reset_index()

# Calculate KPIs
total_revenue = division["Total_Revenue"].sum()
total_profit = division["Total_Profit"].sum()

division["Gross_Margin_Percent"] = (
    division["Total_Profit"] /
    division["Total_Revenue"] * 100
)

division["Revenue_Contribution_Percent"] = (
    division["Total_Revenue"] /
    total_revenue * 100
)

division["Profit_Contribution_Percent"] = (
    division["Total_Profit"] /
    total_profit * 100
)

# Rank divisions
division["Profit_Rank"] = division[
    "Total_Profit"
].rank(method="dense", ascending=False)

division["Margin_Rank"] = division[
    "Gross_Margin_Percent"
].rank(method="dense", ascending=False)

# Save results
division.to_csv(
    "outputs/Division_Performance.csv",
    index=False
)

# Display results
print("\n========== DIVISION PERFORMANCE ==========")
print(division.round(2).to_string(index=False))

# Chart 1: Revenue vs Profit
comparison = division.melt(
    id_vars="Division",
    value_vars=["Total_Revenue", "Total_Profit"],
    var_name="Metric",
    value_name="Amount"
)

plt.figure(figsize=(10, 6))
sns.barplot(
    data=comparison,
    x="Division",
    y="Amount",
    hue="Metric"
)
plt.title("Revenue vs Gross Profit by Division")
plt.tight_layout()
plt.savefig("outputs/division_charts/revenue_vs_profit.png")
plt.show()

# Chart 2: Gross Margin by Division
plt.figure(figsize=(9, 5))
sns.barplot(
    data=division,
    x="Division",
    y="Gross_Margin_Percent"
)
plt.title("Gross Margin by Division")
plt.ylabel("Gross Margin (%)")
plt.tight_layout()
plt.savefig("outputs/division_charts/division_margin.png")
plt.show()

# Chart 3: Profit Contribution
plt.figure(figsize=(8, 8))
plt.pie(
    division["Profit_Contribution_Percent"],
    labels=division["Division"],
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Profit Contribution by Division")
plt.tight_layout()
plt.savefig("outputs/division_charts/profit_contribution.png")
plt.show()

print("\nDivision analysis completed successfully!")