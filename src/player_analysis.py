import pandas as pd
import os

# Load cleaned dataset
df = pd.read_csv("data/processed/matches_cleaned.csv")

# Store player statistics
players = {}

for _, row in df.iterrows():

    player1 = row["team1"]
    player2 = row["team2"]
    winner = row["winner"]

    for player in [player1, player2]:

        if player not in players:
            players[player] = {
                "matches_played": 0,
                "matches_won": 0,
                "matches_lost": 0
            }

        players[player]["matches_played"] += 1

    if winner == 1:
        players[player1]["matches_won"] += 1
        players[player2]["matches_lost"] += 1

    elif winner == 2:
        players[player2]["matches_won"] += 1
        players[player1]["matches_lost"] += 1

# Convert to DataFrame
player_df = pd.DataFrame.from_dict(players, orient="index")

player_df.index.name = "player"

# Calculate win percentage
player_df["win_percentage"] = (
    player_df["matches_won"] /
    player_df["matches_played"] * 100
).round(2)

# Sort by matches won
player_df = player_df.sort_values(
    by="matches_won",
    ascending=False
)

# Save report
os.makedirs("reports", exist_ok=True)

player_df.to_csv("reports/player_performance.csv")

print("PLAYER PERFORMANCE ANALYSIS")
print("============================")

print("\nTotal Players:", len(player_df))

print("\nTop 10 Players:")
print(player_df.head(10))

print("\nPlayer analysis completed!")