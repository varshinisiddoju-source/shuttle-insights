import pandas as pd
import os

# Load cleaned match data
df = pd.read_csv("data/processed/matches_cleaned.csv")

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["year"] = df["date"].dt.year

# Year-wise match growth
yearly = (
    df.groupby("year")
    .size()
    .reset_index(name="total_matches")
    .sort_values("year")
)

yearly["growth_percentage"] = (
    yearly["total_matches"].pct_change() * 100
).round(2)

# Exclude incomplete 2026 data from annual growth comparison
yearly.loc[yearly["year"] == 2026, "growth_percentage"] = None

# Discipline-wise popularity
discipline = (
    df.groupby("discipline")
    .size()
    .reset_index(name="total_matches")
    .sort_values("total_matches", ascending=False)
)

# Country-wise tournament activity
country = (
    df[df["host_location"] != "Unknown"]
    .groupby("host_location")
    .size()
    .reset_index(name="total_matches")
    .sort_values("total_matches", ascending=False)
    .head(10)
)

os.makedirs("reports", exist_ok=True)

yearly.to_csv("reports/yearly_match_growth.csv", index=False)
discipline.to_csv("reports/discipline_popularity.csv", index=False)
country.to_csv("reports/top_host_locations.csv", index=False)

print("SHUTTLEINSIGHTS - POPULARITY ANALYSIS")
print("=====================================")

print("\nYear-wise Match Growth:")
print(yearly.tail(10).to_string(index=False))

print("\nDiscipline Popularity:")
print(discipline.to_string(index=False))

print("\nTop Host Locations:")
print(country.to_string(index=False))

print("\nPopularity Analysis Completed!")