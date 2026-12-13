import pandas as pd
import os

# Load digital engagement data
df = pd.read_csv("data/external/digital_engagement.csv")

# Year-wise digital growth
yearly = (
    df.groupby("year")
    .agg(
        total_followers=("followers", "sum"),
        total_monthly_views=("monthly_views", "sum"),
        average_engagement=("engagement_rate", "mean")
    )
    .reset_index()
)

yearly["follower_growth_percentage"] = (
    yearly["total_followers"].pct_change() * 100
).round(2)

yearly["views_growth_percentage"] = (
    yearly["total_monthly_views"].pct_change() * 100
).round(2)

yearly["average_engagement"] = yearly["average_engagement"].round(2)

# Platform-wise performance
platform = (
    df.groupby("platform")
    .agg(
        total_followers=("followers", "sum"),
        total_monthly_views=("monthly_views", "sum"),
        average_engagement=("engagement_rate", "mean")
    )
    .reset_index()
)

platform["average_engagement"] = platform["average_engagement"].round(2)

os.makedirs("reports", exist_ok=True)

yearly.to_csv("reports/digital_yearly_growth.csv", index=False)
platform.to_csv("reports/platform_performance.csv", index=False)

print("SHUTTLEINSIGHTS - DIGITAL ENGAGEMENT ANALYSIS")
print("=============================================")

print("\nYear-wise Digital Growth:")
print(yearly.to_string(index=False))

print("\nPlatform Performance:")
print(platform.to_string(index=False))

print("\nDigital Analysis Completed!")