import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("outputs/Nassau_Candy_Cleaned.csv")

# Create output folder
Path("outputs/profit_concentration_charts").mkdir(
    parents=True, exist_ok=True
)

sns.set_theme(style="whitegrid")

# Product-level aggregation
product = df.groupby(
    ["Product ID", "Product Name", "Division"]
).agg(
    Total_Revenue=("Sales", "sum"),
    Total_Profit=("Gross Profit", "sum"),
    Total_Cost=("Cost", "sum")
).reset_index()

# Sort products by revenue and calculate cumulative contribution
revenue = product.sort_values(
    "Total_Revenue", ascending=False
).copy()

revenue["Revenue_Contribution_Percent"] = (
    revenue["Total_Revenue"] / revenue["Total_Revenue"].sum() * 100
)

revenue["Cumulative_Revenue_Percent"] = (
    revenue["Revenue_Contribution_Percent"].cumsum()
)

# Sort products by profit and calculate cumulative contribution
profit = product.sort_values(
    "Total_Profit", ascending=False
).copy()

profit["Profit_Contribution_Percent"] = (
    profit["Total_Profit"] / profit["Total_Profit"].sum() * 100
)

profit["Cumulative_Profit_Percent"] = (
    profit["Profit_Contribution_Percent"].cumsum()
)

# Identify number of products needed to reach 80%
revenue_80_count = (
    revenue["Cumulative_Revenue_Percent"] < 80
).sum() + 1

profit_80_count = (
    profit["Cumulative_Profit_Percent"] < 80
).sum() + 1

print("\n========== REVENUE CONCENTRATION ==========")
print(revenue.round(2).to_string(index=False))

print("\n========== PROFIT CONCENTRATION ==========")
print(profit.round(2).to_string(index=False))

print("\n========== PARETO 80/20 SUMMARY ==========")
print(f"Products needed for 80% revenue: {revenue_80_count}")
print(f"Products needed for 80% profit: {profit_80_count}")

# Save results
revenue.to_csv(
    "outputs/Revenue_Concentration.csv", index=False
)

profit.to_csv(
    "outputs/Profit_Concentration.csv", index=False
)

# Chart 1: Revenue Pareto Chart
plt.figure(figsize=(12, 6))
plt.bar(
    revenue["Product Name"],
    revenue["Revenue_Contribution_Percent"]
)
plt.plot(
    revenue["Product Name"],
    revenue["Cumulative_Revenue_Percent"],
    marker="o"
)
plt.axhline(80, linestyle="--", label="80% Target")
plt.xticks(rotation=75, ha="right")
plt.ylabel("Contribution (%)")
plt.title("Revenue Concentration - Pareto Analysis")
plt.legend()
plt.tight_layout()
plt.savefig(
    "outputs/profit_concentration_charts/revenue_pareto.png"
)
plt.show()

# Chart 2: Profit Pareto Chart
plt.figure(figsize=(12, 6))
plt.bar(
    profit["Product Name"],
    profit["Profit_Contribution_Percent"]
)
plt.plot(
    profit["Product Name"],
    profit["Cumulative_Profit_Percent"],
    marker="o"
)
plt.axhline(80, linestyle="--", label="80% Target")
plt.xticks(rotation=75, ha="right")
plt.ylabel("Contribution (%)")
plt.title("Profit Concentration - Pareto Analysis")
plt.legend()
plt.tight_layout()
plt.savefig(
    "outputs/profit_concentration_charts/profit_pareto.png"
)
plt.show()

print("\nProfit Concentration Analysis completed successfully!")