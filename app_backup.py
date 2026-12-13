
import streamlit as st
import pandas as pd
import plotly.express as px
import joblib
import os

st.set_page_config(
    page_title="ShuttleInsights",
    page_icon="🏸",
    layout="wide"
)

st.title("🏸 ShuttleInsights")
st.subheader("Badminton Performance, Financial & Digital Growth Analytics")

# Sidebar Navigation
st.sidebar.title("🏸 ShuttleInsights")
st.sidebar.markdown("Badminton Analytics Platform")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Player Analytics",
        "Financial Analytics",
        "Training Analytics",
        "Digital Analytics",
        "Machine Learning"
    ]
)

# Load datasets
matches = pd.read_csv("data/processed/matches_cleaned.csv")
players = pd.read_csv("reports/player_performance.csv")
budgets = pd.read_csv("reports/player_budget_summary.csv")
training = pd.read_csv("reports/player_training_summary.csv")

matches["date"] = pd.to_datetime(matches["date"], errors="coerce")
matches["year"] = matches["date"].dt.year

st.divider()

# KPI Metrics
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Matches", f"{len(matches):,}")
c2.metric("Players / Team Entries", f"{len(players):,}")
c3.metric("Tournaments", f"{matches['tournament'].nunique():,}")
c4.metric("Years Covered", f"{matches['year'].nunique()}")

st.divider()

# Filters
st.header("🔎 Match Filters")

disciplines = ["All"] + sorted(matches["discipline"].dropna().unique().tolist())
selected_discipline = st.selectbox("Select Discipline", disciplines)

filtered = matches.copy()

if selected_discipline != "All":
    filtered = filtered[filtered["discipline"] == selected_discipline]

# Match trend
st.header("📈 Yearly Match Trends")

yearly = (
    filtered.groupby("year")
    .size()
    .reset_index(name="matches")
)

fig1 = px.line(
    yearly,
    x="year",
    y="matches",
    markers=True,
    title="Matches Played by Year"
)

st.plotly_chart(fig1, use_container_width=True)

# Discipline analysis
st.header("🏸 Discipline Analysis")

discipline_data = (
    matches["discipline"]
    .value_counts()
    .reset_index()
)
discipline_data.columns = ["discipline", "matches"]

fig2 = px.pie(
    discipline_data,
    names="discipline",
    values="matches",
    title="Match Distribution by Discipline"
)

st.plotly_chart(fig2, use_container_width=True)

# Player performance
st.header("🏆 Top 10 Players by Wins")

top_players = players.sort_values(
    "matches_won", ascending=False
).head(10)

fig3 = px.bar(
    top_players.sort_values("matches_won"),
    x="matches_won",
    y="player",
    orientation="h",
    title="Top Players by Matches Won"
)

st.plotly_chart(fig3, use_container_width=True)

st.dataframe(top_players, use_container_width=True)

# Financial analytics
st.header("💰 Player Financial Analytics")
st.caption("Budget values are illustrative estimates in INR.")

st.dataframe(budgets, use_container_width=True)

# Training analytics
st.header("⏱️ Player Training Analytics")
st.caption("Training hours are illustrative estimates.")

st.dataframe(training, use_container_width=True)

# Financial Expense Analysis
st.divider()
st.header("💰 Financial Expense Analysis")

expense_data = pd.read_csv("reports/expense_category_analysis.csv")

fig4 = px.bar(
    expense_data,
    x="expense_category",
    y="annual_cost",
    color="player_level",
    barmode="group",
    title="Annual Expense by Category and Player Level",
    labels={
        "expense_category": "Expense Category",
        "annual_cost": "Annual Cost (INR)",
        "player_level": "Player Level"
    }
)

st.plotly_chart(fig4, use_container_width=True)

# Training Activity Analysis
st.divider()
st.header("⏱️ Training Activity Analysis")

training_data = pd.read_csv("reports/training_activity_analysis.csv")

fig5 = px.bar(
    training_data,
    x="training_activity",
    y="hours_per_week",
    color="player_level",
    barmode="group",
    title="Weekly Training Hours by Activity",
    labels={
        "training_activity": "Training Activity",
        "hours_per_week": "Hours per Week",
        "player_level": "Player Level"
    }
)

st.plotly_chart(fig5, use_container_width=True)

# Digital Interest & Fan Engagement
st.divider()
st.header("📱 Digital Interest & Fan Engagement")

st.caption("Illustrative estimates for demonstration purposes.")

digital_yearly = pd.read_csv("reports/digital_yearly_growth.csv")
platform_data = pd.read_csv("reports/platform_performance.csv")

# Yearly Audience Growth
fig6 = px.line(
    digital_yearly,
    x="year",
    y="total_followers",
    markers=True,
    title="Yearly Digital Audience Growth"
)

st.plotly_chart(fig6, use_container_width=True)

# Platform Followers
fig7 = px.bar(
    platform_data,
    x="platform",
    y="total_followers",
    color="platform",
    title="Platform-wise Followers"
)

st.plotly_chart(fig7, use_container_width=True)

# Platform Engagement
fig8 = px.bar(
    platform_data,
    x="platform",
    y="average_engagement",
    color="platform",
    title="Platform-wise Average Engagement Rate",
    labels={"average_engagement": "Engagement Rate (%)"}
)

st.plotly_chart(fig8, use_container_width=True)

# Machine Learning Predictions
st.divider()
st.header("🤖 Machine Learning - Player Performance Classification")

st.caption(
    "Classification is based on historical match statistics "
    "and the project's predefined performance categories."
)

model = joblib.load("models/player_performance_model.pkl")

matches_played = st.number_input(
    "Matches Played", min_value=1, value=500
)

matches_won = st.number_input(
    "Matches Won", min_value=0, value=350
)

if st.button("Predict Player Performance"):
    matches_lost = matches_played - matches_won

    if matches_won > matches_played:
        st.error("Matches won cannot exceed matches played.")
    else:
        sample = pd.DataFrame([{
            "matches_played": matches_played,
            "matches_won": matches_won,
            "matches_lost": matches_lost
        }])

        prediction = model.predict(sample)[0]

        st.success(f"Performance Category: {prediction}")

# Match Winner Prediction
st.divider()
st.header("🏸 Match Winner Prediction")

st.caption(
    "Demonstration prediction using historical match data. "
    "Results are not guaranteed."
)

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
    matches["tier"].dropna().unique().tolist()
)

round_name = st.selectbox(
    "Round",
    matches["round"].dropna().unique().tolist()
)

host_location = st.text_input(
    "Host Location",
    "New Delhi, India"
)

if st.button("Predict Match Winner"):
    sample_match = pd.DataFrame([{
        "discipline": discipline,
        "tier": tier,
        "round": round_name,
        "host_location": host_location,
        "team1": team1,
        "team2": team2,
        "team1_at_home": False,
        "team2_at_home": False
    }])

    prediction = match_model.predict(sample_match)[0]
    probabilities = match_model.predict_proba(sample_match)[0]

    winner = team1 if prediction == 1 else team2

    st.success(f"Predicted Winner: {winner}")

    st.write("Prediction Probabilities:")
    st.write(f"{team1}: {probabilities[0]*100:.2f}%")
    st.write(f"{team2}: {probabilities[1]*100:.2f}%")
st.success("ShuttleInsights Dashboard Loaded Successfully!")