import pandas as pd
import joblib

# Load saved model
model = joblib.load("models/player_performance_model.pkl")

# Sample player statistics
sample = pd.DataFrame([
    {
        "matches_played": 500,
        "matches_won": 380,
        "matches_lost": 120
    },
    {
        "matches_played": 300,
        "matches_won": 180,
        "matches_lost": 120
    },
    {
        "matches_played": 200,
        "matches_won": 80,
        "matches_lost": 120
    }
])

# Predict performance
predictions = model.predict(sample)

print("PLAYER PERFORMANCE PREDICTION")
print("==============================")

for i, prediction in enumerate(predictions):
    print(f"\nSample Player {i+1}")
    print(f"Matches Played: {sample.iloc[i]['matches_played']}")
    print(f"Predicted Category: {prediction}")

print("\nPlayer Classification Testing Completed!")