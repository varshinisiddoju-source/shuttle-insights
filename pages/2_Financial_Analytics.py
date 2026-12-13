
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Financial Analytics",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Player Financial Analytics")
st.caption("Badminton player budget and expense analysis")

budgets = pd.read_csv("reports/player_budget_summary.csv")
expenses = pd.read_csv("reports/expense_category_analysis.csv")

st.info("All financial values are illustrative estimates in INR.")

# Budget Summary
st.subheader("Annual Player Budget")

fig1 = px.bar(
    budgets,
    x="player_level",
    y="annual_budget",
    color="player_level",
    title="Annual Budget by Player Level"
)

st.plotly_chart(fig1, use_container_width=True)

# Monthly Budget
st.subheader("Monthly Budget Comparison")

fig2 = px.bar(
    budgets,
    x="player_level",
    y="monthly_budget",
    color="player_level",
    title="Monthly Budget by Player Level"
)

st.plotly_chart(fig2, use_container_width=True)

# Expense Category Analysis
st.subheader("Expense Category Analysis")

fig3 = px.bar(
    expenses,
    x="expense_category",
    y="annual_cost",
    color="player_level",
    barmode="group",
    title="Annual Expenses by Category"
)

st.plotly_chart(fig3, use_container_width=True)

st.subheader("Budget Details")
st.dataframe(budgets, use_container_width=True)

st.subheader("Expense Details")
st.dataframe(expenses, use_container_width=True)