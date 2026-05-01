import logging
logger = logging.getLogger("app_log")

logger.setLevel(logging.INFO)

file_handler = logging.FileHandler("logs/app.log")

formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(filename)s - %(message)s"
)

file_handler.setFormatter(formatter)
logger.addHandler(file_handler)