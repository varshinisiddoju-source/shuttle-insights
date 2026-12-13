
from src.db_connection import get_db_connection

connection = get_db_connection()

if connection:
    print("PostgreSQL Connected Successfully!")

    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM matches;")

    result = cursor.fetchone()

    print("Total Matches:", result[0])

    cursor.close()
    connection.close()

else:
    print("Connection Failed!")