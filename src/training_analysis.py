import pandas as pd
import os

# Load training dataset
df = pd.read_csv("data/external/player_training.csv")

# Total weekly training hours by player level
training_summary = (
    df.groupby("player_level")["hours_per_week"]
    .sum()
    .reset_index()
)

training_summary.rename(
    columns={"hours_per_week": "total_hours_per_week"},
    inplace=True
)

# Activity-wise training hours
activity_summary = (
    df.groupby(["player_level", "training_activity"])
    ["hours_per_week"]
    .sum()
    .reset_index()
)

# Save reports
os.makedirs("reports", exist_ok=True)

training_summary.to_csv(
    "reports/player_training_summary.csv", index=False
)

activity_summary.to_csv(
    "reports/training_activity_analysis.csv", index=False
)

print("SHUTTLEINSIGHTS - TRAINING TIME ANALYSIS")
print("========================================")

print("\nWeekly Training Hours:")
print(training_summary.to_string(index=False))

print("\nActivity-wise Training:")
print(activity_summary.to_string(index=False))

print("\nTraining Analysis Completed!")