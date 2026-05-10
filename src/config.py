import os
from dotenv import load_dotenv

# ---------------- LOAD ENV FILE ----------------
load_dotenv()  # loads variables from .env file

# ---------------- EMAIL CONFIG ----------------
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

# ---------------- DRY RUN MODE ----------------
DRY_RUN = os.getenv("DRY_RUN", "True").strip().lower() == "true"


# ---------------- VALIDATION (IMPORTANT) ----------------
if not EMAIL_USER:
    print("⚠️ WARNING: EMAIL_USER not found in .env file")

if not EMAIL_PASS:
    print("⚠️ WARNING: EMAIL_PASS not found in .env file")
    # ..