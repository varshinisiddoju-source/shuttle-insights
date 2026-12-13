import pandas as pd

df = pd.read_csv("data/processed/matches_cleaned.csv")

df["date"] = pd.to_datetime(df["date"])

print("SHUTTLEINSIGHTS - EDA")
print("=====================")

# Matches by year
df["year"] = df["date"].dt.year

print("\nMatches by Year:")
print(df["year"].value_counts().sort_index())

# Discipline analysis
print("\nDiscipline Distribution:")
print(df["discipline"].value_counts())

# Tournament analysis
print("\nTop 10 Tournaments:")
print(df["tournament"].value_counts().head(10))

# Host location analysis
print("\nTop 10 Host Locations:")
print(df["host_location"].value_counts().head(10))
import matplotlib.pyplot as plt
import os

os.makedirs("reports", exist_ok=True)

# 1. Matches by Year
year_counts = df["year"].value_counts().sort_index()

plt.figure(figsize=(12, 5))
year_counts.plot(kind="line", marker="o")
plt.title("Badminton Matches by Year")
plt.xlabel("Year")
plt.ylabel("Number of Matches")
plt.grid(True)
plt.tight_layout()
plt.savefig("reports/matches_by_year.png")
plt.close()

# 2. Discipline Distribution
plt.figure(figsize=(8, 5))
df["discipline"].value_counts().plot(kind="bar")
plt.title("Match Distribution by Discipline")
plt.xlabel("Discipline")
plt.ylabel("Matches")
plt.tight_layout()
plt.savefig("reports/discipline_analysis.png")
plt.close()

# 3. Top 10 Tournaments
plt.figure(figsize=(12, 6))
df["tournament"].value_counts().head(10).plot(kind="barh")
plt.title("Top 10 Badminton Tournaments")
plt.xlabel("Matches")
plt.tight_layout()
plt.savefig("reports/top_tournaments.png")
plt.close()

# 4. Top 10 Host Locations
plt.figure(figsize=(12, 6))
locations = df[df["host_location"] != "Unknown"]
locations["host_location"].value_counts().head(10).plot(kind="barh")
plt.title("Top 10 Tournament Host Locations")
plt.xlabel("Matches")
plt.tight_layout()
plt.savefig("reports/top_host_locations.png")
plt.close()

print("\n4 ANALYTICS CHARTS CREATED SUCCESSFULLY!")