
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Training Analytics",
    page_icon="⏱️",
    layout="wide"
)

st.title("⏱️ Player Training & Time Analytics")
st.caption("Weekly training patterns across player levels")

training = pd.read_csv("reports/player_training_summary.csv")
activities = pd.read_csv("reports/training_activity_analysis.csv")

st.info("Training hours are illustrative estimates, not verified player records.")

# Weekly Training Summary
st.subheader("Weekly Training Hours")

fig1 = px.bar(
    training,
    x="player_level",
    y="total_hours_per_week",
    color="player_level",
    title="Total Weekly Training Hours by Player Level"
)

st.plotly_chart(fig1, use_container_width=True)

# Activity Analysis
st.subheader("Training Activity Comparison")

fig2 = px.bar(
    activities,
    x="training_activity",
    y="hours_per_week",
    color="player_level",
    barmode="group",
    title="Hours Spent on Each Training Activity"
)

st.plotly_chart(fig2, use_container_width=True)

# Training Data
st.subheader("Training Details")

st.dataframe(training, use_container_width=True)

st.subheader("Activity Details")

st.dataframe(activities, use_container_width=True)