import time
import yaml
from datetime import datetime
from etl_pipeline import ETLPipeline
from utils.logger import get_logger

# Logger for the scheduler
logger = get_logger("etl_scheduler")

class ETLScheduler:
    """
    Schedules and runs the ETL process based on the provided configuration.

    Attributes:
        config (dict): The configuration for the scheduler.
        runs (int): Number of times the ETL job has run.
        max_runs (int): Maximum allowed runs before the scheduler stops.
        interval_value (int): Value of the interval between runs.
        interval_unit (str): Unit of the interval (seconds, minutes, hours).
        enabled (bool): Whether the scheduler is enabled.
        days_of_week (list): List of days the job is allowed to run.
        start_time (str): Time of day the first run can occur (HH:MM format).
        run_immediately (bool): If True, runs the ETL job immediately on startup.
        last_run_time (datetime): Timestamp of the last ETL run.
    """

    def __init__(self, config):
        self.config = config
        self.runs = 0
        self.max_runs = config.get("max_runs", None)
        self.interval_value = config["interval"]["value"]
        self.interval_unit = config["interval"]["unit"]
        self.enabled = config.get("enabled", False)
        self.days_of_week = config.get("days_of_week", [])
        self.start_time = config.get("start_time", "00:00")
        self.run_immediately = config.get("run_immediately", False)
        self.last_run_time = None

    def job(self):
        """
        Executes the ETL job. Increments run count, logs progress, and handles exceptions.
        """
        if not self.enabled:
            return

        self.runs += 1
        self.last_run_time = datetime.now()
        logger.info(f" Starting scheduled execution #{self.runs} at {self.last_run_time}")

        try:
            etl = ETLPipeline()
            etl.run()
            logger.info(f" Execution #{self.runs} completed successfully")
        except Exception as e:
            logger.error(f" Execution #{self.runs} failed: {e}")

        if self.max_runs is not None and self.runs >= self.max_runs:
            logger.warning(f" Maximum number of executions ({self.max_runs}) reached. Stopping scheduler.")
            exit(0)

    def get_interval_seconds(self):
        """
        Converts the interval unit and value into total seconds.
        
        Returns:
            int: Interval in seconds.
        
        Raises:
            ValueError: If an unsupported interval unit is provided.
        """
        if self.interval_unit == "seconds":
            return self.interval_value
        elif self.interval_unit == "minutes":
            return self.interval_value * 60
        elif self.interval_unit == "hours":
            return self.interval_value * 3600
        else:
            raise ValueError(f"Unsupported interval unit: {self.interval_unit}. Use 'seconds', 'minutes', or 'hours'.")

    def should_run_today(self):
        """
        Determines whether the job should run today based on the configured days.

        Returns:
            bool: True if the job is allowed to run today, otherwise False.
        """
        if not self.days_of_week:
            return True

        today = datetime.now().strftime("%A").lower()
        return today in [day.lower() for day in self.days_of_week]

    def should_run_now(self):
        """
        Checks if the current time meets the conditions to trigger the ETL run.

        Returns:
            bool: True if it's time to run the job, otherwise False.
        """
        now = datetime.now()

        if self.start_time == "00:00":
            return True

        start_hour, start_minute = map(int, self.start_time.split(":"))
        start_time = now.replace(hour=start_hour, minute=start_minute, second=0, microsecond=0)

        if self.last_run_time is None:
            return now >= start_time

        time_since_last_run = now - self.last_run_time
        return time_since_last_run.total_seconds() >= self.get_interval_seconds()

    def run(self):
        """
        Starts the scheduler loop, checking periodically if conditions are met to execute the ETL job.
        """
        if not self.enabled:
            logger.warning(" Scheduler disabled in configuration. Exiting.")
            return

        interval_seconds = self.get_interval_seconds()

        logger.info(" Scheduler configuration:")
        logger.info(f"   - Interval: every {self.interval_value} {self.interval_unit} ({interval_seconds} seconds)")
        logger.info(f"   - Days: {', '.join(self.days_of_week) if self.days_of_week else 'every day'}")
        logger.info(f"   - Start time: {self.start_time}")
        logger.info(f"   - Max runs: {self.max_runs if self.max_runs else 'unlimited'}")
        logger.info(f"   - Run immediately: {self.run_immediately}")

        if self.run_immediately:
            logger.info(" Running ETL immediately on startup...")
            self.job()

        logger.info(" Scheduler is running. Press Ctrl+C to stop.")

        try:
            while True:
                if self.should_run_today() and self.should_run_now():
                    self.job()

                time.sleep(60)  # Check every 60 seconds

        except KeyboardInterrupt:
            logger.info(" Scheduler stopped by user.")
        except Exception as e:
            logger.error(f" Scheduler encountered an error: {e}")

def main():
    """
    Loads the scheduler configuration from a YAML file and starts the ETL scheduler.
    """
    try:
        with open("config/config.yaml", "r") as f:
            full_config = yaml.safe_load(f)

        schedule_config = full_config.get("schedule", {})

        if not schedule_config:
            logger.error(" No schedule configuration found in config.yaml.")
            return

        scheduler = ETLScheduler(schedule_config)
        scheduler.run()

    except FileNotFoundError:
        logger.error(" config.yaml file not found in config/ directory.")
    except yaml.YAMLError as e:
        logger.error(f" Error parsing config.yaml: {e}")
    except Exception as e:
        logger.error(f" Unexpected error: {e}")

if __name__ == "__main__":
    main()
