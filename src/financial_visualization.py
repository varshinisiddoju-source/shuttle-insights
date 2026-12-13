import pandas as pd
import matplotlib.pyplot as plt
import os

# Load financial reports
budget = pd.read_csv("reports/player_budget_summary.csv")
category = pd.read_csv("reports/expense_category_analysis.csv")

os.makedirs("reports", exist_ok=True)

# Chart 1: Monthly Budget Comparison
plt.figure(figsize=(9, 5))
plt.bar(budget["player_level"], budget["monthly_budget"])

plt.title("Monthly Badminton Budget by Player Level")
plt.xlabel("Player Level")
plt.ylabel("Monthly Budget (INR)")
plt.tight_layout()

plt.savefig("reports/monthly_player_budget.png")
plt.close()

# Chart 2: Expense Category Analysis
plt.figure(figsize=(11, 6))

for level in category["player_level"].unique():
    data = category[category["player_level"] == level]
    plt.plot(
        data["expense_category"],
        data["annual_cost"],
        marker="o",
        label=level
    )

plt.title("Annual Expense Category Analysis")
plt.xlabel("Expense Category")
plt.ylabel("Annual Cost (INR)")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()

plt.savefig("reports/expense_category_comparison.png")
plt.close()

print("FINANCIAL VISUALIZATION COMPLETED!")
print("1. monthly_player_budget.png")
print("2. expense_category_comparison.png")