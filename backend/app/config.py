"""Configurazione letta dal file .env (che non viene pubblicato su GitHub)."""
import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_DIR = Path(__file__).resolve().parents[2]
FRONTEND_DIR = PROJECT_DIR / "frontend"

load_dotenv(PROJECT_DIR / ".env")

DATABASE_URL = os.environ["DATABASE_URL"]
SECRET_KEY = os.environ["SECRET_KEY"]
TOKEN_MINUTES = int(os.getenv("TOKEN_MINUTES", "120"))

ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "amministratore@asylum.example")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "")
# Password del visitatore di prova (se non indicata, la stessa dell'amministratore)
VISITOR_PASSWORD = os.getenv("VISITOR_PASSWORD") or ADMIN_PASSWORD
