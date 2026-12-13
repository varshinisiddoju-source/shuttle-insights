import pandas as pd
import joblib

# Load trained model
model = joblib.load("models/best_match_prediction_model.pkl")

# Sample match input
sample = pd.DataFrame([{
    "discipline": "MS",
    "tier": "HSBC BWF World Tour Super 1000",
    "round": "Final",
    "host_location": "New Delhi, India",
    "team1": "LEE Chong Wei",
    "team2": "LIN Dan",
    "team1_at_home": False,
    "team2_at_home": False
}])

# Predict winner
prediction = model.predict(sample)[0]

# Prediction probabilities
probabilities = model.predict_proba(sample)[0]

print("\nSHUTTLEINSIGHTS - MATCH PREDICTION")
print("=================================")

if prediction == 1:
    print("Predicted Winner: Team 1")
else:
    print("Predicted Winner: Team 2")

print(f"Team 1 Probability: {probabilities[0] * 100:.2f}%")
print(f"Team 2 Probability: {probabilities[1] * 100:.2f}%")

print("\nPrediction Test Completed!")