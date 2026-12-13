import pandas as pd
import os

df = pd.read_csv("data/processed/matches_cleaned.csv")

# Tournament statistics
tournament_stats = (
    df.groupby("tournament")
    .agg(
        total_matches=("tournament", "count"),
        first_year=("date", "min"),
        last_year=("date", "max")
    )
    .sort_values("total_matches", ascending=False)
)

# Tournament tier analysis
tier_stats = df["tier"].value_counts()

# Year-wise tournament activity
df["date"] = pd.to_datetime(df["date"])
year_stats = df.groupby(df["date"].dt.year).size()

os.makedirs("reports", exist_ok=True)

tournament_stats.to_csv("reports/tournament_analysis.csv")
tier_stats.to_csv("reports/tournament_tier_analysis.csv")
year_stats.to_csv("reports/tournament_year_analysis.csv")

print("TOURNAMENT ANALYTICS")
print("====================")

print("\nTotal Unique Tournaments:", df["tournament"].nunique())

print("\nTop 10 Tournaments:")
print(tournament_stats.head(10))

print("\nTournament Tier Distribution:")
print(tier_stats)

print("\nTournament Analysis Completed!")