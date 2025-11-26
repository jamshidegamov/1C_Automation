"""
Logging configuration
"""
import logging
from datetime import datetime
from config import Config

def setup_logger(name='1c_automation'):
    """Setup application logger"""
    
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    
    # Create log file name with date
    log_file = Config.LOG_FOLDER / f"{name}_{datetime.now().strftime('%Y%m%d')}.log"
    
    # File handler
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(logging.INFO)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    # Add handlers
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger
