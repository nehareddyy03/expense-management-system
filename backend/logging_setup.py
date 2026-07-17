import logging
from pathlib import Path

LOG_FILE = Path(__file__).parent / "server.log"

logging.FileHandler(LOG_FILE)

def setup_logger(name, log_file=LOG_FILE, level=logging.DEBUG):
    # Create a custom logger
    logger = logging.getLogger(name)

    # Configure the custom logger
    logger.setLevel(level)
    file_handler = logging.FileHandler(log_file)
    formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s -%(message)s")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger