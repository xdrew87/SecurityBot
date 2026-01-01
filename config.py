import os
from dotenv import load_dotenv

load_dotenv()

# Discord Bot
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
COMMAND_PREFIX = "!"
BOT_ACTIVITY = "security scans"

# API Keys
VIRUSTOTAL_API_KEY = os.getenv("VIRUSTOTAL_API_KEY", "")
ABUSEIPDB_API_KEY = os.getenv("ABUSEIPDB_API_KEY", "")

# Scanner Settings
PORT_SCAN_TIMEOUT = 30
PORT_SCAN_MAX_PORTS = 1000
RATE_LIMIT_ENABLED = True

# Database (optional)
DATABASE_URL = os.getenv("DATABASE_URL", "")

# Features
ENABLE_PORT_SCANNER = True
ENABLE_URL_ANALYZER = True
ENABLE_IP_LOOKUP = True
ENABLE_SSL_CHECKER = True
ENABLE_PASSWORD_CHECKER = True

# Logging
LOG_LEVEL = "INFO"
LOG_FILE = "logs/bot.log"
