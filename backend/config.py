import os
from dotenv import load_dotenv

# Load environment variables from the project's .env file
load_dotenv()

# Application configuration
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
SESSION_SECRET_KEY = os.getenv("SESSION_SECRET_KEY")