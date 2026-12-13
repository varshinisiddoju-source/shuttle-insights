import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("data/processed/match_prediction_data.csv")

X = df.drop(columns=["winner"])
y = df["winner"]

categorical = [
    "discipline", "tier", "round",
    "host_location", "team1", "team2"
]

numeric = ["team1_at_home", "team2_at_home"]

preprocessor = ColumnTransformer([
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
    ("num", "passthrough", numeric)
])

model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(max_iter=1000))
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model.fit(X_train, y_train)

os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/best_match_prediction_model.pkl")

print("BEST MODEL SAVED SUCCESSFULLY!")
print("Model: Logistic Regression")
print("File: models/best_match_prediction_model.pkl")