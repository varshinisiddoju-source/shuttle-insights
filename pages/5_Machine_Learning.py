
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Machine Learning",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Machine Learning & Predictive Analytics")
st.caption("Badminton match prediction and player performance classification")

st.divider()

# Player Performance Classification
st.header("🏆 Player Performance Classification")

player_model = joblib.load(
    "models/player_performance_model.pkl"
)

col1, col2 = st.columns(2)

with col1:
    played = st.number_input(
        "Matches Played",
        min_value=1,
        value=500
    )

with col2:
    won = st.number_input(
        "Matches Won",
        min_value=0,
        value=350
    )

if st.button("Classify Player Performance"):
    if won > played:
        st.error("Matches won cannot exceed matches played.")
    else:
        sample = pd.DataFrame([{
            "matches_played": played,
            "matches_won": won,
            "matches_lost": played - won
        }])

        result = player_model.predict(sample)[0]

        st.success(f"Performance Category: {result}")

st.caption(
    "Classification reproduces categories defined using historical win percentage; "
    "it is not a prediction of future performance."
)

st.divider()

# Match Winner Prediction
st.header("🏸 Match Winner Prediction")

match_model = joblib.load(
    "models/best_match_prediction_model.pkl"
)

discipline = st.selectbox(
    "Discipline",
    ["MS", "WS", "MD", "WD", "XD"]
)

team1 = st.text_input("Team 1", "LEE Chong Wei")
team2 = st.text_input("Team 2", "LIN Dan")

tier = st.selectbox(
    "Tournament Tier",
    [
        "HSBC BWF World Tour Super 1000",
        "HSBC BWF World Tour Super 750",
        "HSBC BWF World Tour Super 500",
        "HSBC BWF World Tour Super 300"
    ]
)

round_name = st.selectbox(
    "Match Round",
    ["Final", "Semi Final", "Quarter Final", "Round of 16"]
)

host_location = st.text_input(
    "Host Location",
    "New Delhi, India"
)

if st.button("Predict Match Winner"):
    if not team1.strip() or not team2.strip():
        st.error("Please enter both team names.")
    elif team1.strip() == team2.strip():
        st.error("Please enter two different teams.")
    else:
        sample = pd.DataFrame([{
            "discipline": discipline,
            "tier": tier,
            "round": round_name,
            "host_location": host_location,
            "team1": team1,
            "team2": team2,
            "team1_at_home": False,
            "team2_at_home": False
        }])

        prediction = match_model.predict(sample)[0]
        probabilities = match_model.predict_proba(sample)[0]

        winner = team1 if prediction == 1 else team2

        st.success(f"Predicted Winner: {winner}")

        st.write(f"{team1}: {probabilities[0]*100:.2f}%")
        st.write(f"{team2}: {probabilities[1]*100:.2f}%")

st.warning(
    "Match predictions are experimental estimates based on historical data, "
    "not guaranteed outcomes."
)