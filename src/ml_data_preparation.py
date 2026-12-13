import pandas as pd
import os

# Load cleaned dataset
df = pd.read_csv("data/processed/matches_cleaned.csv")

# Select prediction features
features = [
    "discipline",
    "tier",
    "round",
    "host_location",
    "team1",
    "team2",
    "team1_at_home",
    "team2_at_home"
]

target = "winner"

# Create ML dataset
ml_df = df[features + [target]].copy()

# Handle missing values
ml_df = ml_df.fillna("Unknown")

# Save prepared dataset
os.makedirs("data/processed", exist_ok=True)

ml_df.to_csv(
    "data/processed/match_prediction_data.csv",
    index=False
)

print("MACHINE LEARNING DATA PREPARATION")
print("=================================")

print("\nDataset Shape:")
print(ml_df.shape)

print("\nFeatures:")
print(features)

print("\nTarget Distribution:")
print(ml_df[target].value_counts())

print("\nPrepared ML Dataset Saved Successfully!")