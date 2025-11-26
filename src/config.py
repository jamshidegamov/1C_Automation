"""
Configuration loader
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Get project root directory
PROJECT_ROOT = Path(__file__).parent.parent

# Load environment variables
# Load .env with absolute path to ensure it works
env_file = PROJECT_ROOT / 'config' / '.env'
load_dotenv(env_file, override=True)
print(f"[Config] Loading from: {env_file}")
print(f"[Config] File exists: {env_file.exists()}")

class Config:
    """Configuration settings"""
    
    # Database
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = os.getenv('DB_PORT', '5432')
    DB_NAME = os.getenv('DB_NAME', 'c1_reports')
    DB_USER = os.getenv('DB_USER', 'postgres')
    DB_PASSWORD = os.getenv('DB_PASSWORD')
    
    # Telegram
    TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
    TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')
    
    # Folders
    INPUT_FOLDER = PROJECT_ROOT / os.getenv('INPUT_FOLDER', 'input')
    OUTPUT_FOLDER = PROJECT_ROOT / os.getenv('OUTPUT_FOLDER', 'output')
    ARCHIVE_FOLDER = PROJECT_ROOT / os.getenv('ARCHIVE_FOLDER', 'archive')
    LOG_FOLDER = PROJECT_ROOT / os.getenv('LOG_FOLDER', 'logs')
    
    # Schedule
    DAILY_RUN_TIME = os.getenv('DAILY_RUN_TIME', '09:00')
    CHECK_INTERVAL = int(os.getenv('CHECK_INTERVAL_SECONDS', '300'))
    
    # File settings
    FILE_PATTERN = os.getenv('FILE_PATTERN', '*.xlsx')
    ARCHIVE_FILES = os.getenv('ARCHIVE_PROCESSED_FILES', 'True') == 'True'
    
    @classmethod
    def get_db_url(cls):
        """Get PostgreSQL connection URL"""
        return f"postgresql://{cls.DB_USER}:{cls.DB_PASSWORD}@{cls.DB_HOST}:{cls.DB_PORT}/{cls.DB_NAME}"
