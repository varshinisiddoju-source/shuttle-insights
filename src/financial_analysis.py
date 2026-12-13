import pandas as pd
import os

# Load financial dataset
df = pd.read_csv("data/external/player_expenses.csv")

# Convert all expenses into monthly costs
df["monthly_cost"] = df.apply(
    lambda row: row["estimated_cost_inr"] / 12
    if row["frequency"] == "Annual"
    else row["estimated_cost_inr"],
    axis=1
)

# Calculate annual cost
df["annual_cost"] = df["monthly_cost"] * 12

# Budget by player level
budget_summary = (
    df.groupby("player_level")
    .agg(
        monthly_budget=("monthly_cost", "sum"),
        annual_budget=("annual_cost", "sum")
    )
    .round(2)
)

# Category-wise expenses
category_summary = (
    df.groupby(["player_level", "expense_category"])
    ["annual_cost"]
    .sum()
    .reset_index()
)

os.makedirs("reports", exist_ok=True)

budget_summary.to_csv("reports/player_budget_summary.csv")
category_summary.to_csv("reports/expense_category_analysis.csv", index=False)

print("SHUTTLEINSIGHTS - FINANCIAL ANALYTICS")
print("====================================")

print("\nPlayer Budget Summary:")
print(budget_summary)

print("\nCategory-wise Expenses:")
print(category_summary.to_string(index=False))

print("\nFinancial Analysis Completed!")