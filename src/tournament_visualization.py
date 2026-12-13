import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("reports", exist_ok=True)

# Load tournament analysis
df = pd.read_csv("reports/tournament_analysis.csv")

# Top 10 tournaments
top10 = df.nlargest(10, "total_matches").sort_values("total_matches")

plt.figure(figsize=(12, 6))
plt.barh(top10["tournament"], top10["total_matches"])
plt.title("Top 10 Badminton Tournaments")
plt.xlabel("Total Matches")
plt.tight_layout()
plt.savefig("reports/top_tournaments_analysis.png")
plt.close()

# Tournament tier distribution
tiers = pd.read_csv("reports/tournament_tier_analysis.csv")

plt.figure(figsize=(12, 6))
plt.barh(tiers["tier"], tiers["count"])
plt.title("Tournament Tier Distribution")
plt.xlabel("Number of Matches")
plt.tight_layout()
plt.savefig("reports/tournament_tier_distribution.png")
plt.close()

print("TOURNAMENT CHARTS CREATED SUCCESSFULLY!")