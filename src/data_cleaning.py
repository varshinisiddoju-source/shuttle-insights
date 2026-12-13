import pandas as pd

# Load raw dataset
df = pd.read_csv("data/raw/matches.csv")

print("Original Dataset:", df.shape)

# Convert date column
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Handle missing values
df["round"] = df["round"].fillna("Unknown")
df["host_location"] = df["host_location"].fillna("Unknown")

# Remove exact duplicate records
df = df.drop_duplicates()

# Check winner values
df = df[df["winner"].isin([1, 2])]

# Create processed folder
import os
os.makedirs("data/processed", exist_ok=True)

# Save cleaned dataset
df.to_csv("data/processed/matches_cleaned.csv", index=False)

print("\nDATA CLEANING COMPLETED")
print("Cleaned Dataset:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())
print("\nCleaned file saved successfully!")