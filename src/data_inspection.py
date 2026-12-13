import pandas as pd

# Load badminton match data
df = pd.read_csv("data/raw/matches.csv")

print("SHUTTLEINSIGHTS - DATA INSPECTION")
print("--------------------------------")

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDataset Information:")
print(df.info())