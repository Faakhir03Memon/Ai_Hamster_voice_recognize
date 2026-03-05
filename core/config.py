import os
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets"
LOGS_DIR = BASE_DIR / "logs"
INTRUDER_LOGS_DIR = LOGS_DIR / "intruder"

# Security Limits
MAX_VOICE_ATTEMPTS = 3
MAX_PASSWORD_ATTEMPTS = 5
LOCKOUT_TIME_MINUTES = 10

# Auth Settings
TRIGGER_PHRASE = "memon sahab here"
VOICE_SIMILARITY_THRESHOLD = 0.95

# Theme Colors
COLOR_BG = "#0A0A0A"
COLOR_NEON_BLUE = "#00F0FF"
COLOR_NEON_GREEN = "#39FF14"
COLOR_NEON_RED = "#FF003C"

def ensure_directories():
    for d in [ASSETS_DIR, LOGS_DIR, INTRUDER_LOGS_DIR]:
        d.mkdir(parents=True, exist_ok=True)
