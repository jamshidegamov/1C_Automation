import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port='5432',
    database='c1_reports',
    user='postgres',
    password='1234'
)

cursor = conn.cursor()
cursor.execute("DROP TABLE IF EXISTS reports_data;")
conn.commit()

print("✅ Table dropped successfully!")

cursor.close()
conn.close()
