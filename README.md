

\# 🏸 ShuttleInsights



\### Badminton Performance, Financial \& Digital Growth Analytics



\## Project Overview

ShuttleInsights is an integrated badminton analytics platform developed using Python, SQL concepts, Machine Learning and Streamlit.



The platform analyzes badminton match performance, tournament trends, player budgets, training activities and digital audience growth.



\## Key Modules



1\. Player Performance Analytics

2\. Match \& Tournament Analytics

3\. Financial Analytics

4\. Training \& Time Analytics

5\. Popularity \& Growth Analytics

6\. Digital Interest \& Fan Engagement

7\. Machine Learning \& Predictive Analytics



\## Technology Stack



\- Python

\- Pandas and NumPy

\- Matplotlib and Plotly

\- Scikit-learn

\- PostgreSQL

\- Streamlit

\- Git and GitHub



\## Machine Learning Models



\- Match Winner Prediction using Logistic Regression

\- Player Performance Classification using Logistic Regression



\## Dashboard Features



\- Interactive KPI metrics

\- Player performance charts

\- Tournament trend analysis

\- Financial budget comparisons

\- Training activity visualization

\- Digital audience growth analysis

\- ML prediction interface



\## Data Sources \& Limitations



\- Match dataset: Historical badminton match records.

\- Financial data: Illustrative estimates in INR.

\- Training data: Illustrative weekly training estimates.

\- Digital engagement data: Illustrative estimates, not verified platform statistics.



Machine Learning outputs are experimental and should not be treated as guaranteed predictions.



\## Project Structure



```text

ShuttleInsights/

│

├── data/

│   ├── raw/

│   ├── processed/

│   └── external/

│

├── models/

├── reports/

├── src/

├── pages/

│

├── app.py

├── README.md

└── requirements.txt

```



\## Run the Application



Install dependencies:



```bash

pip install -r requirements.txt

```



Run Streamlit:



```bash

streamlit run app.py

```



\## Project Outcome



ShuttleInsights combines sports analytics, financial insights, digital growth analysis and machine learning in a single interactive dashboard.


## PostgreSQL & SQL Analytics

ShuttleInsights integrates PostgreSQL with Python and Streamlit for database-driven badminton analytics.

### Database
- PostgreSQL 18
- Database: shuttleinsights_db
- Match Records: 104,939

### SQL Analytics
1. Year-wise Match Trends
2. Discipline-wise Match Analysis
3. Team Performance Analysis
4. Tournament Analysis
5. Home vs Away Performance
6. Match Outcome Distribution

### Integration
- psycopg2 for PostgreSQL connectivity
- Python Pandas for SQL data retrieval
- Streamlit for interactive dashboards
- Plotly for data visualization

Database credentials are maintained separately using environment variables.
