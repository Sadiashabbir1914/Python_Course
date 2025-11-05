import psycopg2

try:
    conn = psycopg2.connect(
        host = "localhost",
        database = "postgres",
        user = "postgres",
        password = "1511",
        port = "5432"
    )
    print("Connection to PostgreSQL successful!")

except psycopg2.Error as e:
    print(f"Error connecting to PostgreSQL: {e}")

cur = conn.cursor()