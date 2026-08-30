"""Shared settings for the Othoba.com automation project."""
import os
from dotenv import load_dotenv

# Reads a local .env file (not committed - see .gitignore) into the
# environment, so TEST_PHONE/TEST_PASSWORD below can be filled in
# without ever putting real credentials in a Python file that gets
# zipped, shared between teammates, or pushed to GitHub.
load_dotenv()

BASE_URL = "https://othoba.com"
BROWSER = "chrome"
IMPLICIT_WAIT = 5      # seconds - applied once per driver session
EXPLICIT_WAIT = 10     # seconds - used by BasePage when waiting for elements

# Set these in a local .env file (see .env.example for the format).
TEST_PHONE = os.environ.get("OTHOBA_TEST_PHONE", "")
TEST_PASSWORD = os.environ.get("OTHOBA_TEST_PASSWORD", "")

# Off by default so you can still watch the browser while debugging.
# Turn on for faster/quieter runs once things are stable - see README.
HEADLESS = os.environ.get("HEADLESS", "false").lower() == "true"
