import pandas as pd
import matplotlib.pyplot as plt
import os

training = pd.read_csv("reports/player_training_summary.csv")
activity = pd.read_csv("reports/training_activity_analysis.csv")

os.makedirs("reports", exist_ok=True)

# Chart 1: Weekly Training Hours
plt.figure(figsize=(9, 5))

plt.bar(
    training["player_level"],
    training["total_hours_per_week"]
)

plt.title("Weekly Training Hours by Player Level")
plt.xlabel("Player Level")
plt.ylabel("Hours per Week")
plt.tight_layout()

plt.savefig("reports/weekly_training_hours.png")
plt.close()

# Chart 2: Activity-wise Training Comparison
pivot_data = activity.pivot(
    index="training_activity",
    columns="player_level",
    values="hours_per_week"
)

pivot_data.plot(kind="bar", figsize=(11, 6))

plt.title("Training Activity Comparison")
plt.xlabel("Training Activity")
plt.ylabel("Hours per Week")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("reports/training_activity_comparison.png")
plt.close()

print("TRAINING VISUALIZATION COMPLETED!")
print("1. weekly_training_hours.png")
print("2. training_activity_comparison.png")