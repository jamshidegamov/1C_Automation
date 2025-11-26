"""
Scheduler for automated runs
"""
import schedule
import time
import asyncio
from main import ReportAutomation
from config import Config
from logger import setup_logger

logger = setup_logger('scheduler')

def run_automation():
    """Wrapper to run async automation"""
    logger.info("Scheduled run triggered")
    automation = ReportAutomation()
    asyncio.run(automation.process_all_files())

def main():
    """Setup and run scheduler"""
    print("="*60)
    print("1C Automation Scheduler")
    print("="*60)
    print()
    logger.info(f"Scheduler started. Daily run time: {Config.DAILY_RUN_TIME}")
    
    # Schedule daily run
    schedule.every().day.at(Config.DAILY_RUN_TIME).do(run_automation)
    
    # Also check for new files every N seconds
    schedule.every(Config.CHECK_INTERVAL).seconds.do(run_automation)
    
    print(f"✓ Scheduler running")
    print(f"  Daily run: {Config.DAILY_RUN_TIME}")
    print(f"  Check interval: every {Config.CHECK_INTERVAL} seconds")
    print(f"  Press Ctrl+C to stop")
    print()
    
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger.info("Scheduler stopped by user")
        print("\n✓ Scheduler stopped")
