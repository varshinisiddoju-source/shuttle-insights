import pandas as pd
import os

# Load player performance report
df = pd.read_csv("reports/player_performance.csv")

# Remove invalid records
df = df[df["matches_played"] >= 10].copy()

# Create performance categories
def classify_performance(row):
    if row["win_percentage"] >= 70:
        return "High Performance"
    elif row["win_percentage"] >= 55:
        return "Medium Performance"
    else:
        return "Low Performance"

df["performance_category"] = df.apply(
    classify_performance,
    axis=1
)

# Save dataset
os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/player_performance_ml.csv",
    index=False
)

print("PLAYER PERFORMANCE ML DATASET")
print("================================")

print("\nDataset Shape:")
print(df.shape)

print("\nPerformance Categories:")
print(df["performance_category"].value_counts())

print("\nDataset Saved Successfully!")