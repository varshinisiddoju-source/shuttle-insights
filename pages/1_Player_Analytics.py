
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Player Analytics", page_icon="🏆", layout="wide")

st.title("🏆 Player Performance Analytics")
st.caption("Badminton player performance insights")

players = pd.read_csv("reports/player_performance.csv")

# KPI Metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Player Entries", f"{len(players):,}")
col2.metric("Total Matches Won", f"{players['matches_won'].sum():,}")
col3.metric("Average Win Rate", f"{players['win_percentage'].mean():.2f}%")

st.divider()

# Top Players
st.subheader("Top 10 Players by Matches Won")

top_players = players.nlargest(10, "matches_won")

fig = px.bar(
    top_players.sort_values("matches_won"),
    x="matches_won",
    y="player",
    orientation="h",
    title="Top Players"
)

st.plotly_chart(fig, use_container_width=True)

# Win Percentage
st.subheader("Player Win Percentage")

minimum_matches = st.slider(
    "Minimum Matches Played",
    min_value=10,
    max_value=500,
    value=100
)

filtered = players[players["matches_played"] >= minimum_matches]

top_win_rate = filtered.nlargest(10, "win_percentage")

fig2 = px.bar(
    top_win_rate,
    x="player",
    y="win_percentage",
    title="Top Players by Win Percentage"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Complete Player Statistics")
st.dataframe(players, use_container_width=True)