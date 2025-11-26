import os
from pathlib import Path
from dotenv import load_dotenv

# Get project root
PROJECT_ROOT = Path(__file__).parent
env_path = PROJECT_ROOT / 'config' / '.env'

print("="*60)
print("Testing Configuration File")
print("="*60)
print()
print(f"Looking for .env at: {env_path}")
print(f"File exists: {env_path.exists()}")
print()

# Load the .env file
load_dotenv(env_path)

print("Environment Variables:")
print(f"  DB_HOST: {os.getenv('DB_HOST')}")
print(f"  DB_PORT: {os.getenv('DB_PORT')}")
print(f"  DB_NAME: {os.getenv('DB_NAME')}")
print(f"  DB_USER: {os.getenv('DB_USER')}")
print(f"  DB_PASSWORD: {os.getenv('DB_PASSWORD')}")
print()
print(f"  TELEGRAM_CHAT_ID: {os.getenv('TELEGRAM_CHAT_ID')}")
print()

if os.getenv('DB_PASSWORD'):
    print("✅ Password is loaded correctly!")
else:
    print("❌ Password NOT loaded!")