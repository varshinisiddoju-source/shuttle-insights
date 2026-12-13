
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Digital Analytics",
    page_icon="📱",
    layout="wide"
)

st.title("📱 Digital Interest & Fan Engagement")
st.caption("Badminton digital audience growth and platform analysis")

yearly = pd.read_csv("reports/digital_yearly_growth.csv")
platforms = pd.read_csv("reports/platform_performance.csv")

st.info("Digital engagement figures are illustrative estimates.")

# Platform KPIs
col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Followers",
    f"{platforms['total_followers'].sum():,}"
)

col2.metric(
    "Monthly Views",
    f"{platforms['total_monthly_views'].sum():,}"
)

col3.metric(
    "Average Engagement",
    f"{platforms['average_engagement'].mean():.2f}%"
)

st.divider()

# Yearly Growth
st.subheader("Yearly Digital Audience Growth")

fig1 = px.line(
    yearly,
    x="year",
    y="total_followers",
    markers=True,
    title="Digital Audience Growth Over Time"
)

st.plotly_chart(fig1, use_container_width=True)

# Platform Followers
st.subheader("Platform-wise Followers")

fig2 = px.bar(
    platforms,
    x="platform",
    y="total_followers",
    color="platform",
    title="Followers by Platform"
)

st.plotly_chart(fig2, use_container_width=True)

# Platform Views
st.subheader("Monthly Views by Platform")

fig3 = px.bar(
    platforms,
    x="platform",
    y="total_monthly_views",
    color="platform",
    title="Monthly Digital Views"
)

st.plotly_chart(fig3, use_container_width=True)

# Engagement
st.subheader("Platform Engagement Rate")

fig4 = px.bar(
    platforms,
    x="platform",
    y="average_engagement",
    color="platform",
    title="Average Engagement Rate (%)"
)

st.plotly_chart(fig4, use_container_width=True)

st.subheader("Platform Performance Details")
st.dataframe(platforms, use_container_width=True)