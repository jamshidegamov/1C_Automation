"""
Database operations
"""
import psycopg2
from sqlalchemy import create_engine
import pandas as pd
from config import Config

class DatabaseManager:
    """Manage PostgreSQL database operations"""
    
    
    
    def __init__(self):
        self.config = {
            'host': 'localhost',
            'port': '5432',
            'database': 'c1_reports',
            'user': 'postgres',
            'password': '1234'
        }
        self.engine = None

    def connect(self):
        """Create database connection"""
        try:
            conn = psycopg2.connect(**self.config)
            return conn
        except Exception as e:
            print(f"❌ Database connection error: {e}")
            return None
    
    def create_engine(self):
        """Create SQLAlchemy engine"""
        if not self.engine:
            connection_string = "postgresql://postgres:1234@localhost:5432/c1_reports"
            self.engine = create_engine(connection_string)
            return self.engine
    
    def create_table(self, table_name, columns):
        """Create table if not exists"""
        conn = self.connect()
        if not conn:
            return False
        
        try:
            cursor = conn.cursor()
            
            col_defs = [f"{name} {dtype}" for name, dtype in columns.items()]
            create_stmt = f"""
                CREATE TABLE IF NOT EXISTS {table_name} (
                    id SERIAL PRIMARY KEY,
                    {', '.join(col_defs)},
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """
            
            cursor.execute(create_stmt)
            conn.commit()
            
            print(f"✓ Table '{table_name}' ready")
            
            cursor.close()
            conn.close()
            return True
            
        except Exception as e:
            print(f"❌ Error creating table: {e}")
            return False
    
    def insert_dataframe(self, df, table_name, if_exists='append'):
        """Insert pandas DataFrame into database"""
        try:
            engine = self.create_engine()
            df.to_sql(table_name, engine, if_exists=if_exists, index=False)
            print(f"✓ Inserted {len(df)} rows into {table_name}")
            return True
        except Exception as e:
            print(f"❌ Error inserting data: {e}")
            return False
    
    def test_connection(self):
        """Test database connection"""
        conn = self.connect()
        if conn:
            print("✅ PostgreSQL connection successful!")
            conn.close()
            return True
        return False
