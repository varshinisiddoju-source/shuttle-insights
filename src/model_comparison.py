import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, f1_score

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

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2,
    random_state=42, stratify=y
)

models = {
    "Baseline": DummyClassifier(strategy="most_frequent"),
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced",
        n_jobs=-1
    )
}

results = []

for name, classifier in models.items():
    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", classifier)
    ])

    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)

    results.append({
        "model": name,
        "accuracy": round(accuracy_score(y_test, predictions) * 100, 2),
        "f1_score": round(f1_score(y_test, predictions) * 100, 2)
    })

result_df = pd.DataFrame(results)

print("\nMODEL COMPARISON")
print("================")
print(result_df.to_string(index=False))

result_df.to_csv("reports/model_comparison.csv", index=False)

print("\nModel comparison completed!")