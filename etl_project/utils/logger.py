import logging
import colorlog
import os
from datetime import datetime

class ETLLogger:
    """
    Logging system for the ETL pipeline.
    Supports colored console output and optional file logging.

    Attributes:
        name (str): Logger name.
        log_level (int): Logging level (e.g., logging.INFO).
        log_file (str): Path to the log file, if provided.
        logger (logging.Logger): The actual logger instance.
        date_format (str): Date format used in log messages.
    """

    def __init__(self, name="climate_etl", log_level="INFO", log_file=None):
        """
        Initializes the ETLLogger with colorized console output and optional file logging.

        Args:
            name (str): Name of the logger.
            log_level (str): Logging level as a string (e.g., "DEBUG", "INFO").
            log_file (str): Optional path to the log file.
        """
        self.name = name
        self.log_level = getattr(logging, log_level.upper())
        self.log_file = log_file

        self.logger = logging.getLogger(name)
        self.logger.setLevel(self.log_level)
        self.logger.propagate = False

        # Clear existing handlers to avoid duplicate logs
        self.logger.handlers.clear()

        self.date_format = "%Y-%m-%d %H:%M:%S"

        self._setup_console_handler()
        if log_file:
            self._setup_file_handler()

    def _setup_console_handler(self):
        """
        Sets up the console handler with colorized log output using colorlog.
        """
        console_handler = colorlog.StreamHandler()

        console_format = colorlog.ColoredFormatter(
            "%(log_color)s[%(asctime)s] %(name)s - %(levelname)s%(reset)s: %(message)s",
            datefmt=self.date_format,
            log_colors={
                'DEBUG':    'cyan',
                'INFO':     'green',
                'WARNING':  'yellow',
                'ERROR':    'red',
                'CRITICAL': 'bold_red',
            },
            secondary_log_colors={
                'message': {
                    'DEBUG':    'cyan',
                    'INFO':     'white',
                    'WARNING':  'yellow',
                    'ERROR':    'red',
                    'CRITICAL': 'bold_red',
                }
            }
        )

        console_handler.setFormatter(console_format)
        self.logger.addHandler(console_handler)

    def _setup_file_handler(self):
        """
        Sets up the file handler for persistent logging to a file.
        Creates the directory if it doesn't exist.
        """
        log_dir = os.path.dirname(self.log_file)
        if log_dir and not os.path.exists(log_dir):
            os.makedirs(log_dir)

        file_handler = logging.FileHandler(self.log_file, encoding='utf-8')

        file_format = logging.Formatter(
            "[%(asctime)s] %(name)s - %(levelname)s: %(message)s",
            datefmt=self.date_format
        )

        file_handler.setFormatter(file_format)
        self.logger.addHandler(file_handler)

    def debug(self, message):
        """Logs a DEBUG message (used for detailed technical info)."""
        self.logger.debug(message)

    def info(self, message):
        """Logs an INFO message (general flow information)."""
        self.logger.info(message)

    def warning(self, message):
        """Logs a WARNING message (unexpected, but not critical)."""
        self.logger.warning(message)

    def error(self, message):
        """Logs an ERROR message (functionality failure)."""
        self.logger.error(message)

    def critical(self, message):
        """Logs a CRITICAL message (system-wide failure)."""
        self.logger.critical(message)

    def log_etl_start(self, cities_count):
        """
        Logs the start of an ETL process.

        Args:
            cities_count (int): Number of cities configured for ETL.
        """
        self.info(f" Starting ETL Pipeline - {cities_count} cities configured")

    def log_etl_complete(self, records_processed, duration_seconds):
        """
        Logs the completion of the ETL process.

        Args:
            records_processed (int): Total records processed.
            duration_seconds (float): Execution duration in seconds.
        """
        self.info(f" ETL Pipeline completed - {records_processed} records processed in {duration_seconds:.2f}s")

    def log_api_request(self, city, status_code=None):
        """
        Logs an API request for a specific city.

        Args:
            city (str): Name of the city.
            status_code (int, optional): HTTP status code of the response.
        """
        if status_code:
            self.info(f" API Request: {city} (Status: {status_code})")
        else:
            self.info(f" API Request: {city}")

    def log_api_error(self, city, error):
        """
        Logs an API error.

        Args:
            city (str): City name where the error occurred.
            error (str): Error message or exception details.
        """
        self.error(f" API Error for {city}: {error}")

    def log_db_operation(self, operation, table, records_count=None):
        """
        Logs a database operation.

        Args:
            operation (str): Type of DB operation (INSERT, UPDATE, DELETE).
            table (str): Table name involved.
            records_count (int, optional): Number of records affected.
        """
        if records_count:
            self.info(f" DB {operation}: {records_count} records in table {table}")
        else:
            self.info(f" DB {operation}: table {table}")

    def log_db_error(self, operation, error):
        """
        Logs a database error.

        Args:
            operation (str): Type of operation during which the error occurred.
            error (str): Error message or exception details.
        """
        self.error(f" DB Error during {operation}: {error}")

    def log_scheduler_info(self, interval, next_run=None):
        """
        Logs information about the scheduler configuration.

        Args:
            interval (str): Interval between executions.
            next_run (str, optional): Next scheduled run time.
        """
        if next_run:
            self.info(f" Scheduler: next run in {interval} (scheduled for {next_run})")
        else:
            self.info(f" Scheduler configured: running every {interval}")

    def log_config_loaded(self, config_file):
        """
        Logs when configuration has been loaded.

        Args:
            config_file (str): Path to the configuration file.
        """
        self.info(f"Configuration loaded: {config_file}")


def get_logger(name="climate_etl", log_level=None, log_file=None):
    """
    Convenience function to create and return a configured logger.

    Args:
        name (str): Name of the logger.
        log_level (str, optional): Logging level (DEBUG, INFO, WARNING, etc).
        log_file (str, optional): Path to a log file.

    Returns:
        ETLLogger: An instance of the configured logger.
    """
    if log_level is None:
        log_level = os.environ.get('LOG_LEVEL', 'INFO')

    if log_file is None:
        log_file = os.environ.get('LOG_FILE', '/app/logs/etl.log')

    return ETLLogger(name=name, log_level=log_level, log_file=log_file)

