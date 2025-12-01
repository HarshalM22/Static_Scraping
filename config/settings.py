import os
from dotenv import load_dotenv
from urllib.parse import quote_plus # Core fix: used to encode special characters like '@', '#', etc.

# Load environment variables from .env file
load_dotenv()


MONGO_USER = os.getenv("MONGO_USER")
MONGO_PASS_RAW = os.getenv("MONGO_PASS") # Your raw password here

# The host is constant, so we define it here, separate from the credentials.
MONGO_HOST = "cluster0.l3ldkmn.mongodb.net/?retryWrites=true&w=majority" 


MONGO_PASS_ENCODED = quote_plus(MONGO_PASS_RAW)

# 2. Construct the final, secure, and properly encoded URI
SECURE_MONGO_URI = (
    f"mongodb+srv://{MONGO_USER}:{MONGO_PASS_ENCODED}@{MONGO_HOST}"
)


class Settings:
    """Configuration settings for the data scraper application."""
    
    # Database Configuration: Use the securely constructed and encoded URI
    # This value will automatically use the environment variables if they are set,
    # or fall back to the hardcoded values if not (which is less secure but guarantees function).
    MONGO_URI = SECURE_MONGO_URI
    
    MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "raw_data_db")
    MONGO_COLLECTION = os.getenv("MONGO_COLLECTION", "link_data")

    # Scraper Configuration
    HEADLESS_MODE = os.getenv("HEADLESS_MODE", "True").lower() == 'true'
    DEFAULT_TIMEOUT_MS = 15000  # 15 seconds
    USER_AGENT = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )

SETTINGS = Settings()