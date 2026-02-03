import logging
import sys
from logging.handlers import RotatingFileHandler

def setup_logging(log_file="trading_bot.log"):
    """
    Configures logging to both console and file.
    """
    # Create a custom logger
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.DEBUG)  # Capture everything at DEBUG level

    # Create handlers
    c_handler = logging.StreamHandler(sys.stdout)
    f_handler = RotatingFileHandler(log_file, maxBytes=5*1024*1024, backupCount=2)

    c_handler.setLevel(logging.INFO)  # Console shows INFO and above
    f_handler.setLevel(logging.DEBUG) # File shows DEBUG and above

    # Create formatters and add it to handlers
    c_format = logging.Formatter('%(message)s') # Cleaner console output
    f_format = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    
    c_handler.setFormatter(c_format)
    f_handler.setFormatter(f_format)

    # Add handlers to the logger
    if not logger.handlers:
        logger.addHandler(c_handler)
        logger.addHandler(f_handler)
    
    return logger
