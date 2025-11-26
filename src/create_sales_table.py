import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port='5432',
    database='c1_reports',
    user='postgres',
    password='1234'
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS daily_sales (
    id SERIAL PRIMARY KEY,
    day VARCHAR(255),
    total VARCHAR(255),
    column3 VARCHAR(255),
    column4 VARCHAR(255),
    column5 VARCHAR(255),
    column6 VARCHAR(255),
    column7 VARCHAR(255),
    column8 VARCHAR(255),
    column9 VARCHAR(255),
    column10 VARCHAR(255),
    column11 VARCHAR(255),
    column12 VARCHAR(255),
    column13 VARCHAR(255),
    column14 VARCHAR(255),
    column15 VARCHAR(255),
    column16 VARCHAR(255),
    column17 VARCHAR(255),
    column18 VARCHAR(255),
    column19 VARCHAR(255),
    column20 VARCHAR(255),
    column21 VARCHAR(255),
    column22 VARCHAR(255),
    column23 VARCHAR(255),
    column24 VARCHAR(255),
    file_name VARCHAR(255),
    processed_at TIMESTAMP
)
""")

conn.commit()
print("✅ Table created!")
cursor.close()
conn.close()