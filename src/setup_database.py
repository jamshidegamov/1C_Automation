"""
Database setup script
"""
from database import DatabaseManager
from config import Config

def setup_database():
    """Create database and tables"""
    print("="*60)
    print("Database Setup")
    print("="*60)
    print()
    
    db = DatabaseManager()
    
    # Test connection
    print("Testing PostgreSQL connection...")
    if not db.test_connection():
        print()
        print("❌ Cannot connect to PostgreSQL!")
        print()
        print("Please check:")
        print("1. PostgreSQL is running")
        print("2. config/.env has correct password")
        print("3. Database 'c1_reports' exists")
        return False
    
    print()
    
    # Create table - customize columns based on your 1C data
    print("Creating table...")
    columns = {
        'date': 'VARCHAR(255)',
    'number': 'VARCHAR(100)',
    'sender_code': 'VARCHAR(100)',
    'sender': 'VARCHAR(255)',
    'receiver_code': 'VARCHAR(100)',
    'receiver': 'VARCHAR(255)',
    'box': 'VARCHAR(100)',
    'status': 'VARCHAR(100)',
    'arrival_date': 'VARCHAR(255)',
    'close_date': 'VARCHAR(255)',
    'department': 'VARCHAR(255)',
    'buying_group': 'VARCHAR(255)',
    'category': 'VARCHAR(255)',
    'subcategory': 'VARCHAR(255)',
    'optioncode': 'VARCHAR(255)',
    'model': 'VARCHAR(255)',
    'color_code': 'VARCHAR(100)',
    'color': 'VARCHAR(255)',
    'fit': 'VARCHAR(255)',
    'theme': 'VARCHAR(255)',
    'style': 'VARCHAR(255)',
    'collection_season': 'VARCHAR(100)',
    'sales_season': 'VARCHAR(100)',
    'barcode': 'VARCHAR(100)',
    'size': 'VARCHAR(100)',
    'qty_plan': 'DECIMAL(12,2)',
    'qty_fact': 'DECIMAL(12,2)',
    'diff': 'DECIMAL(12,2)',
    'surplus': 'DECIMAL(12,2)',
    'shortage': 'DECIMAL(12,2)',
    'file_name': 'VARCHAR(255)',
    'processed_at': 'TIMESTAMP'
    }
    
    success = db.create_table('reports_data', columns)
    
    if success:
        print()
        print("="*60)
        print("✅ Database setup complete!")
        print("="*60)
        print()
        print("Table created: reports_data")
        print("Columns:", list(columns.keys()))
        print()
        print("Next step: Place files in input/ folder and run:")
        print("  py src/main.py")
    else:
        print()
        print("❌ Database setup failed")
        print("Please check the error messages above")

if __name__ == "__main__":
    setup_database()
