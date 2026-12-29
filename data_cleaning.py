import pandas as pd

# Load the original dataset
file_path = "data/Nassau Candy Distributor.csv"

df = pd.read_csv(file_path)

# Dataset overview
print("\n========== DATASET OVERVIEW ==========")

print("Dataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\n========== DATA TYPES ==========")
print(df.dtypes)

# Missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print("Duplicate Rows:", df.duplicated().sum())

# Numerical summary
print("\n========== NUMERICAL SUMMARY ==========")
print(df[["Sales", "Units", "Gross Profit", "Cost"]].describe())

# Validate financial records
print("\n========== FINANCIAL VALIDATION ==========")

print("Zero Sales:", (df["Sales"] == 0).sum())
print("Negative Sales:", (df["Sales"] < 0).sum())
print("Zero Units:", (df["Units"] == 0).sum())
print("Negative Cost:", (df["Cost"] < 0).sum())

# Check Gross Profit calculation
df["Calculated Profit"] = df["Sales"] - df["Cost"]

mismatches = (
    (df["Gross Profit"] - df["Calculated Profit"]).abs() > 0.01
).sum()

print("Profit Calculation Mismatches:", mismatches)

print("\n========== INSPECTION COMPLETED ==========")