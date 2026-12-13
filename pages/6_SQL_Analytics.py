
import streamlit as st
import plotly.express as px

from src.sql_analysis import (
    get_yearly_trends,
    get_discipline_analysis,
    get_team_performance,
    get_tournament_analysis,
    get_home_away_analysis,
    get_match_outcome_analysis
)
from src.sql_analysis import (
    get_yearly_trends,
    get_discipline_analysis,
    get_team_performance
)

st.set_page_config(
    page_title="SQL Analytics",
    page_icon="🏸",
    layout="wide"
)

st.title("🏸 ShuttleInsights - SQL Analytics")
st.write("Live analytics retrieved from PostgreSQL database.")

# Yearly Trends
st.header("Year-wise Match Trends")

yearly_df = get_yearly_trends()

if not yearly_df.empty:
    fig = px.line(
        yearly_df,
        x="match_year",
        y="total_matches",
        markers=True,
        title="Year-wise Badminton Matches"
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("No yearly data available.")

# Discipline Analysis
st.header("Discipline-wise Match Analysis")

discipline_df = get_discipline_analysis()

if not discipline_df.empty:
    fig = px.bar(
        discipline_df,
        x="discipline",
        y="total_matches",
        title="Matches by Discipline"
    )
    st.plotly_chart(fig, use_container_width=True)

# Team Performance
st.header("Top 10 Winning Teams")

team_df = get_team_performance()

if not team_df.empty:
    st.dataframe(team_df, use_container_width=True)

    fig = px.bar(
        team_df,
        x="team_name",
        y="total_wins",
        title="Top 10 Teams by Wins"
    )
    st.plotly_chart(fig, use_container_width=True)

st.success("PostgreSQL SQL Analytics Loaded Successfully!")

# Tournament Analysis
st.header("Tournament Analysis")

tournament_df = get_tournament_analysis()

if not tournament_df.empty:
    st.dataframe(tournament_df, use_container_width=True)

    fig = px.bar(
        tournament_df,
        x="tournament",
        y="total_matches",
        title="Top 10 Tournaments by Matches"
    )
    st.plotly_chart(fig, use_container_width=True)


# Home vs Away Analysis
st.header("Home vs Away Performance")

home_away_df = get_home_away_analysis()

if not home_away_df.empty:
    st.dataframe(home_away_df, use_container_width=True)

    fig = px.bar(
        home_away_df,
        x="match_location_type",
        y="home_team_wins",
        title="Home Team Wins"
    )
    st.plotly_chart(fig, use_container_width=True)


# Match Outcome Analysis
st.header("Match Outcome Distribution")

outcome_df = get_match_outcome_analysis()

if not outcome_df.empty:
    fig = px.pie(
        outcome_df,
        names="match_outcome",
        values="total_matches",
        title="Match Outcome Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)