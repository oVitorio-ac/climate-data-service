import os
from dotenv import load_dotenv

# Load environment variables from .env and secrets.env files
load_dotenv()

# List of required environment variables
required_vars = [
    "POSTGRESQL_HOST",
    "POSTGRESQL_PORT",
    "POSTGRESQL_USER",
    "POSTGRESQL_PW",
    "POSTGRESQL_DB",
    "API_KEY",
]

# Validate that all required environment variables are present
missing_vars = [var for var in required_vars if not os.environ.get(var)]
if missing_vars:
    raise EnvironmentError(f"❌ Missing environment variables: {missing_vars}")

# Parse and assign environment variables to Python variables with appropriate types
POSTGRESQL_HOST = os.environ.get("POSTGRESQL_HOST")
POSTGRESQL_PORT = int(os.environ.get("POSTGRESQL_PORT"))
POSTGRESQL_USER = os.environ.get("POSTGRESQL_USER")
POSTGRESQL_PW = os.environ.get("POSTGRESQL_PW")
POSTGRESQL_DB = os.environ.get("POSTGRESQL_DB")
API_KEY = os.environ.get("API_KEY")
