"""
Setup Daily Sales table
"""
import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port='5432',
    database='c1_reports',
    user='postgres',
    password='1234'
)

cursor = conn.cursor()

# Create daily_sales table
create_table = \"\"\"
CREATE TABLE IF NOT EXISTS daily_sales (
    id SERIAL PRIMARY KEY,
    day VARCHAR(255),
    total VARCHAR(255),
    net_sales_amount VARCHAR(255),
    net_sales_amount_pct VARCHAR(255),
    net_sales_qty VARCHAR(255),
    sales_amount VARCHAR(255),
    sales_qty VARCHAR(255),
    sales_commission VARCHAR(255),
    returns_amount VARCHAR(255),
    returns_qty VARCHAR(255),
    visitors_trx VARCHAR(255),
    visitors_men VARCHAR(255),
    visitors_women VARCHAR(255),
    visitors_qty VARCHAR(255),
    visitors_cr_pct VARCHAR(255),
    transaction_trx VARCHAR(255),
    transaction_upt VARCHAR(255),
    transaction_atv VARCHAR(255),
    transaction_asp VARCHAR(255),
    discount_gross_amount VARCHAR(255),
    discount_amount VARCHAR(255),
    discount_pct_line VARCHAR(255),
    discount_pct_grp VARCHAR(255),
    return_pct_line VARCHAR(255),
    file_name VARCHAR(255),
    processed_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
\"\"\"

cursor.execute(create_table)
conn.commit()

print(\"✅ Daily Sales table created successfully!\")

cursor.close()
conn.close()
