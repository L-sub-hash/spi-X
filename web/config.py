from dotenv import load_dotenv
import os

load_dotenv()

HIBP_API_KEY = os.getenv("HIBP_API_KEY")
SHODAN_API_KEY = os.getenv("SHODAN_API_KEY")
DEBUG_MODE = os.getenv("DEBUG_MODE", "false").lower() == "true"
