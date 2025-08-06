import os
import json
import requests
import yaml
from datetime import datetime
from utils.postgres_adapter import PostgreSQLConnection
from utils.env_loader import (
    API_KEY,
    POSTGRESQL_HOST,
    POSTGRESQL_PORT,
    POSTGRESQL_DB,
    POSTGRESQL_USER,
    POSTGRESQL_PW,
)
from utils.logger import get_logger

# Initialize database connection (singleton)
db = PostgreSQLConnection(
    host=POSTGRESQL_HOST,
    port=POSTGRESQL_PORT,
    database=POSTGRESQL_DB,
    user=POSTGRESQL_USER,
    password=POSTGRESQL_PW,
)

# Logger for ETL process
logger = get_logger("etl_pipeline")


class ETLPipeline:
    """
    Main class for managing the ETL (Extract, Transform, Load) process.
    
    Attributes:
        config (dict): Loaded configuration from YAML file.
        api_key (str): API key for the weather service.
        base_url (str): Base URL for API requests.
        cities (list): List of cities to query data for.
    """

    def __init__(self, config_path="config/config.yaml"):
        """
        Initialize the ETL pipeline with configuration.

        Args:
            config_path (str): Path to the YAML config file.
        """
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)
        self.api_key = API_KEY
        self.base_url = self.config["api"]["base_url"]
        self.cities = self.config["cities"]
        logger.log_config_loaded(config_path)

    def extract(self):
        """
        Extract weather data for each configured city from the external API.

        Returns:
            list: List of extracted data in raw JSON format.
        """
        extracted_data = []
        start_time = datetime.now()

        logger.log_etl_start(len(self.cities))
        logger.info("Starting data extraction from API...")

        for city in self.cities:
            try:
                url = f"{self.base_url}?key={self.api_key}&q={city}&lang=pt"
                response = requests.get(url)
                response.raise_for_status()
                data = response.json()

                if isinstance(data, dict):
                    extracted_data.append(data)
                    logger.log_api_request(city, response.status_code)
                else:
                    logger.warning(f"Unexpected response for {city}: {data}")
            except Exception as e:
                logger.log_api_error(city, str(e))

        duration = (datetime.now() - start_time).total_seconds()
        logger.info(f"Extraction completed: {len(extracted_data)} cities in {duration:.2f}s")
        return extracted_data

    def transform(self, data):
        """
        Transform the raw API data into a structured format for database insertion.

        Args:
            data (list): List of raw weather data.

        Returns:
            list: Transformed data as dictionaries with required fields.
        """
        transformed = []
        start_time = datetime.now()

        logger.info("Starting data transformation...")

        for item in data:
            try:
                transformed.append(
                    {
                        "city": item["location"]["name"],
                        "region": item["location"]["region"],
                        "country": item["location"]["country"],
                        "temp_c": item["current"]["temp_c"],
                        "wind_kph": item["current"]["wind_kph"],
                        "humidity": item["current"]["humidity"],
                        "last_updated": item["current"]["last_updated"],
                    }
                )
            except KeyError as e:
                logger.error(f"Missing key during transformation: {e}")

        duration = (datetime.now() - start_time).total_seconds()
        logger.info(f"Transformation completed: {len(transformed)} records in {duration:.2f}s")
        return transformed

    def load(self, records):
        """
        Load the transformed data into the PostgreSQL database.

        Args:
            records (list): List of transformed records to insert.
        """
        insert_query = """
            INSERT INTO weather (city, region, country,
                                 temp_c, wind_kph, humidity, last_updated)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        start_time = datetime.now()
        successful_inserts = 0

        logger.info("Starting data load into database...")

        with db as conn:
            cursor = conn.cursor()
            for r in records:
                try:
                    cursor.execute(
                        insert_query,
                        (
                            r["city"],
                            r["region"],
                            r["country"],
                            r["temp_c"],
                            r["wind_kph"],
                            r["humidity"],
                            r["last_updated"],
                        ),
                    )
                    successful_inserts += 1
                    logger.debug(f"Inserted data for {r['city']}")
                except Exception as e:
                    logger.log_db_error("INSERT", f"{r['city']}: {str(e)}")
            cursor.close()

        duration = (datetime.now() - start_time).total_seconds()
        logger.log_db_operation("INSERT", "weather", successful_inserts)
        logger.info(f"Load completed: {successful_inserts} records in {duration:.2f}s")

    def run(self):
        """
        Executes the full ETL pipeline: Extract -> Transform -> Load.
        Logs the process and handles errors.
        """
        start_time = datetime.now()
        logger.info("Running ETL Pipeline...")

        try:
            raw_data = self.extract()
            if not raw_data:
                logger.warning("No data extracted. Skipping transformation and load.")
                return

            transformed_data = self.transform(raw_data)
            if not transformed_data:
                logger.warning("No data transformed. Skipping load.")
                return

            self.load(transformed_data)

            total_duration = (datetime.now() - start_time).total_seconds()
            logger.log_etl_complete(len(transformed_data), total_duration)

        except Exception as e:
            logger.critical(f"Critical error in ETL Pipeline: {str(e)}")
            raise
