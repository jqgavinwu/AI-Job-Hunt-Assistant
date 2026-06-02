import os
from dotenv import load_dotenv

load_dotenv()

USAJOBS_API_KEY = os.getenv("USAJOBS_API_KEY")
USAJOBS_USER_EMAIL = os.getenv("USAJOBS_USER_EMAIL")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")