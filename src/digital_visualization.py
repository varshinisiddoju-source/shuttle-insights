import pandas as pd
import matplotlib.pyplot as plt
import os

yearly = pd.read_csv("reports/digital_yearly_growth.csv")
platform = pd.read_csv("reports/platform_performance.csv")

os.makedirs("reports", exist_ok=True)

# Chart 1: Year-wise Follower Growth
plt.figure(figsize=(9, 5))
plt.plot(
    yearly["year"],
    yearly["total_followers"],
    marker="o"
)
plt.title("Year-wise Digital Audience Growth")
plt.xlabel("Year")
plt.ylabel("Total Followers")
plt.grid(True)
plt.tight_layout()
plt.savefig("reports/digital_audience_growth.png")
plt.close()

# Chart 2: Platform-wise Followers
plt.figure(figsize=(9, 5))
plt.bar(platform["platform"], platform["total_followers"])
plt.title("Platform-wise Audience Comparison")
plt.xlabel("Platform")
plt.ylabel("Total Followers")
plt.tight_layout()
plt.savefig("reports/platform_followers.png")
plt.close()

# Chart 3: Engagement Rate
plt.figure(figsize=(9, 5))
plt.bar(
    platform["platform"],
    platform["average_engagement"]
)
plt.title("Average Engagement Rate by Platform")
plt.xlabel("Platform")
plt.ylabel("Engagement Rate (%)")
plt.tight_layout()
plt.savefig("reports/platform_engagement.png")
plt.close()

print("DIGITAL VISUALIZATION COMPLETED!")
print("1. digital_audience_growth.png")
print("2. platform_followers.png")
print("3. platform_engagement.png")