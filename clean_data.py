import pandas as pd
from pathlib import Path

# Load original dataset
df = pd.read_csv("data/Nassau Candy Distributor.csv")

print("Original Dataset Shape:", df.shape)

# Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

# Standardize text columns
text_columns = [
    "Ship Mode",
    "Country/Region",
    "City",
    "State/Province",
    "Division",
    "Region",
    "Product Name"
]

for column in text_columns:
    df[column] = df[column].str.strip()

# Remove invalid financial records
df = df[
    (df["Sales"] > 0) &
    (df["Units"] > 0) &
    (df["Cost"] >= 0)
].copy()

# Remove records with invalid dates
df = df.dropna(subset=["Order Date", "Ship Date"])

# Calculate gross profit again for validation
df["Gross Profit"] = df["Sales"] - df["Cost"]

# Create output folder
Path("outputs").mkdir(exist_ok=True)

# Save cleaned dataset
df.to_csv("outputs/Nassau_Candy_Cleaned.csv", index=False)

print("\n========== CLEANING RESULTS ==========")
print("Cleaned Dataset Shape:", df.shape)
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())

print("\nCleaned dataset saved successfully!")