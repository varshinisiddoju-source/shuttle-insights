import pandas as pd
import matplotlib.pyplot as plt
import os

yearly = pd.read_csv("reports/yearly_match_growth.csv")
discipline = pd.read_csv("reports/discipline_popularity.csv")
country = pd.read_csv("reports/top_host_locations.csv")

os.makedirs("reports", exist_ok=True)

# Chart 1: Year-wise Match Growth
yearly_full = yearly[yearly["year"] < 2026]

plt.figure(figsize=(11, 5))
plt.plot(
    yearly_full["year"],
    yearly_full["total_matches"],
    marker="o"
)

plt.title("Year-wise Badminton Match Growth")
plt.xlabel("Year")
plt.ylabel("Total Matches")
plt.grid(True)
plt.tight_layout()
plt.savefig("reports/yearly_match_growth.png")
plt.close()

# Chart 2: Discipline Popularity
plt.figure(figsize=(9, 5))
plt.bar(
    discipline["discipline"],
    discipline["total_matches"]
)

plt.title("Badminton Discipline Analysis")
plt.xlabel("Discipline")
plt.ylabel("Total Matches")
plt.tight_layout()
plt.savefig("reports/discipline_popularity.png")
plt.close()

# Chart 3: Top Host Locations
plt.figure(figsize=(11, 6))
plt.barh(
    country["host_location"],
    country["total_matches"]
)

plt.title("Top 10 Badminton Tournament Host Locations")
plt.xlabel("Total Matches")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("reports/top_host_locations_chart.png")
plt.close()

print("POPULARITY VISUALIZATION COMPLETED!")
print("1. yearly_match_growth.png")
print("2. discipline_popularity.png")
print("3. top_host_locations_chart.png")