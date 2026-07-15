import os
import logging
from logging.handlers import RotatingFileHandler

def setup_logger(name: str = "automation_framework", log_file: str = "logs/framework.log", level=logging.INFO):
    """
    Sets up a standard logger with a console and rotating file handler.
    """
    # Adapt log file name for pytest-xdist parallel processes to avoid file locks
    worker_id = os.getenv("PYTEST_XDIST_WORKER")
    if worker_id:
        base, ext = os.path.splitext(log_file)
        log_file = f"{base}_{worker_id}{ext}"

    # Ensure log directory exists
    log_dir = os.path.dirname(log_file)
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir)

    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Prevent adding multiple handlers if setup is called multiple times
    if not logger.handlers:
        # Formatter
        formatter = logging.Formatter(
            '[%(asctime)s] [%(levelname)s] [%(name)s] [%(filename)s:%(lineno)d]: %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )

        # Console Handler
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        console_handler.setLevel(level)
        logger.addHandler(console_handler)

        # File Handler
        file_handler = RotatingFileHandler(log_file, maxBytes=10*1024*1024, backupCount=5, encoding="utf-8")
        file_handler.setFormatter(formatter)
        file_handler.setLevel(level)
        logger.addHandler(file_handler)

    return logger

# Pre-configured root framework logger
logger = setup_logger()
