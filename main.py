import pandas as pd
import smtplib
import schedule
import time
import logging
import os
from datetime import datetime
from email.message import EmailMessage
from src.config import EMAIL_USER, EMAIL_PASS, SMTP_SERVER, SMTP_PORT, DRY_RUN

# ---------------- SETUP ----------------
os.makedirs("logs", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------------- EMAIL FUNCTION ----------------
def send_email(to_email, name, subject, body):

    if DRY_RUN:
        print(f"[DRY RUN] Email → {name} ({to_email})")
        logging.info(f"DRY RUN email to {to_email}")
        return "SUCCESS"

    try:
        msg = EmailMessage()
        msg["From"] = EMAIL_USER
        msg["To"] = to_email
        msg["Subject"] = subject
        msg.set_content(body)

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_USER, EMAIL_PASS)
            server.send_message(msg)

        logging.info(f"EMAIL SENT → {to_email}")
        return "SUCCESS"

    except Exception as e:
        logging.error(f"FAILED EMAIL → {to_email} | {e}")
        return "FAILED"


# ---------------- CORE ENGINE ----------------
def automation_engine():

    try:
        # Load data
        contacts = pd.read_csv("data/contacts.csv")
        reminders = pd.read_csv("data/reminders.csv")

        # Safety check
        if contacts.empty or reminders.empty:
            print("❌ CSV files are empty")
            return

        # IMPORTANT FIX: prevent column conflict
        contacts = contacts.rename(columns={"name": "contact_name"})
        reminders = reminders.rename(columns={"name": "reminder_name"})

        # Merge datasets
        data = pd.merge(reminders, contacts, on="email")

        print(f"Loaded Contacts: {len(contacts)}")
        print(f"Loaded Reminders: {len(reminders)}")
        print(f"Merged Data: {len(data)}")

        # PROCESS ALL DATA (no time filter for testing)
        pending = data

        results = []

        for _, row in pending.iterrows():

            # SAFE NAME HANDLING
            name = row.get("contact_name", "User")

            template_path = f"templates/{row['template_name']}.txt"

            if not os.path.exists(template_path):
                print(f"Missing template: {template_path}")
                continue

            with open(template_path, "r", encoding="utf-8") as f:
                template = f.read()

            # PERSONALIZE MESSAGE
            body = template.replace("{{name}}", name)
            body = body.replace("{{task}}", row["reminder_text"])

            subject = f"Reminder: {row['task']}"

            status = send_email(
                row["email"],
                name,
                subject,
                body
            )

            results.append([
                name,
                row["email"],
                row["task"],
                status,
                datetime.now()
            ])

        # ---------------- REPORT ----------------
        df = pd.DataFrame(results, columns=[
            "Name", "Email", "Task", "Status", "Time"
        ])

        

        os.makedirs("outputs", exist_ok=True)

        df.to_csv(os.path.join("outputs", "report.csv"), index=False)

        print("📊 Report generated successfully")

    except Exception as e:
        logging.error(f"ENGINE ERROR: {e}")
        print(f"ERROR: {e}")


# ---------------- RUN ONCE (FIXED) ----------------
if __name__ == "__main__":

    print(f"System Started | Mode: {'DRY RUN' if DRY_RUN else 'LIVE'}")

    automation_engine()

    print("Execution Completed")
    # ...