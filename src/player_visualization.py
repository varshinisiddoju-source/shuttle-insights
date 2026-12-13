import pandas as pd
import matplotlib.pyplot as plt
import os

# Load player performance report
df = pd.read_csv("reports/player_performance.csv")

os.makedirs("reports", exist_ok=True)

# Top 10 players by wins
top_wins = df.nlargest(10, "matches_won").sort_values("matches_won")

plt.figure(figsize=(12, 6))
plt.barh(top_wins["player"], top_wins["matches_won"])
plt.title("Top 10 Players by Match Wins")
plt.xlabel("Matches Won")
plt.tight_layout()
plt.savefig("reports/top_players_by_wins.png")
plt.close()

# Top 10 players by win percentage
top_percentage = (
    df[df["matches_played"] >= 100]
    .nlargest(10, "win_percentage")
    .sort_values("win_percentage")
)

plt.figure(figsize=(12, 6))
plt.barh(
    top_percentage["player"],
    top_percentage["win_percentage"]
)
plt.title("Top 10 Players by Win Percentage")
plt.xlabel("Win Percentage")
plt.tight_layout()
plt.savefig("reports/top_players_by_win_percentage.png")
plt.close()

print("PLAYER PERFORMANCE CHARTS CREATED!")