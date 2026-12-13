
import pandas as pd
from src.db_connection import get_db_connection


def get_sql_data(query):
    connection = get_db_connection()

    if connection is None:
        return pd.DataFrame()

    try:
        df = pd.read_sql_query(query, connection)
        return df

    except Exception as error:
        print("SQL Query Error:", error)
        return pd.DataFrame()

    finally:
        connection.close()


def get_yearly_trends():
    query = """
        SELECT *
        FROM yearly_match_trends
        ORDER BY match_year;
    """
    return get_sql_data(query)


def get_discipline_analysis():
    query = """
        SELECT *
        FROM discipline_analysis
        ORDER BY total_matches DESC;
    """
    return get_sql_data(query)


def get_team_performance():
    query = """
        SELECT *
        FROM team_performance
        ORDER BY total_wins DESC
        LIMIT 10;
    """
    return get_sql_data(query)

def get_tournament_analysis():
    query = """
        SELECT *
        FROM tournament_analysis
        ORDER BY total_matches DESC
        LIMIT 10;
    """
    return get_sql_data(query)


def get_home_away_analysis():
    query = """
        SELECT *
        FROM home_away_analysis;
    """
    return get_sql_data(query)


def get_match_outcome_analysis():
    query = """
        SELECT *
        FROM match_outcome_analysis
        ORDER BY total_matches DESC;
    """
    return get_sql_data(query)