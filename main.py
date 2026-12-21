
import logging
import os
import smtplib
from datetime import datetime
from email.message import EmailMessage

import pandas as pd

from src.config import (
    EMAIL_USER,
    EMAIL_PASS,
    SMTP_SERVER,
    SMTP_PORT,
    DRY_RUN,
)

from agensi_skill.scripts.validate_contacts import (
    validate_contacts,
    validate_reminders,
)

# ---------------- SETUP ----------------

os.makedirs("logs", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

CONTACTS_PATH = "data/contacts.csv"
REMINDERS_PATH = "data/reminders.csv"
REPORT_PATH = "outputs/report.csv"


# ---------------- EMAIL FUNCTION ----------------

def send_email(to_email, name, subject, body):

    if DRY_RUN:
        print(f"[DRY RUN] Email prepared for {name} ({to_email})")
        logging.info(f"DRY RUN email prepared for {to_email}")
        return "DRY RUN"

    try:
        if not EMAIL_USER or not EMAIL_PASS:
            raise ValueError("Email credentials are missing.")

        msg = EmailMessage()
        msg["From"] = EMAIL_USER
        msg["To"] = to_email
        msg["Subject"] = subject
        msg.set_content(body)

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_USER, EMAIL_PASS)
            server.send_message(msg)

        logging.info(f"EMAIL SENT to {to_email}")
        return "SENT"

    except Exception as error:
        logging.error(f"FAILED EMAIL to {to_email}: {error}")
        return "FAILED"


# ---------------- VALIDATION ----------------

def validate_input_files():

    print("\nValidating input files...")

    contacts_result = validate_contacts(CONTACTS_PATH)
    reminders_result = validate_reminders(REMINDERS_PATH)

    print("\nCONTACTS VALIDATION")
    print("Total:", contacts_result["total"])
    print("Valid:", contacts_result["valid_count"])
    print("Invalid:", contacts_result["invalid_count"])

    print("\nREMINDERS VALIDATION")
    print("Total:", reminders_result["total"])
    print("Valid:", reminders_result["valid_count"])
    print("Invalid:", reminders_result["invalid_count"])

    if (
        contacts_result["invalid_count"] > 0
        or reminders_result["invalid_count"] > 0
    ):
        raise ValueError(
            "Input validation failed. No emails will be processed."
        )

    return contacts_result, reminders_result


# ---------------- CORE AUTOMATION ENGINE ----------------

def automation_engine():

    results = []

    try:
        # 1. Validate CSV files before processing
        contacts_result, reminders_result = validate_input_files()

        # 2. Load validated data
        contacts = pd.DataFrame(contacts_result["valid_records"])
        reminders = pd.DataFrame(reminders_result["valid_records"])

        if contacts.empty or reminders.empty:
            print("No contacts or reminders available.")
            return

        # 3. Prepare data for merging
        contacts = contacts.rename(
            columns={"name": "contact_name"}
        )

        reminders = reminders.rename(
            columns={"name": "reminder_name"}
        )

        # 4. Match reminders with contacts
        data = pd.merge(
            reminders,
            contacts,
            on="email",
            how="left",
            indicator=True,
        )

        unmatched = data[data["_merge"] != "both"]

        if not unmatched.empty:
            print(
                f"Validation stopped: {len(unmatched)} reminder(s) "
                "have no matching contact."
            )
            logging.error("Unmatched reminder contacts detected.")

            for _, row in unmatched.iterrows():
                results.append([
                    row.get("reminder_name", ""),
                    row.get("email", ""),
                    row.get("task", ""),
                    "NO MATCHING CONTACT",
                    datetime.now(),
                ])

            data = data[data["_merge"] == "both"]

        data = data.drop(columns=["_merge"])

        print("\nDATA SUMMARY")
        print("Loaded contacts:", len(contacts))
        print("Loaded reminders:", len(reminders))
        print("Matched reminders:", len(data))
        print("Unmatched reminders:", len(unmatched))

        # 5. Prepare email execution
        if data.empty:
            print("No matched reminders to process.")
        else:
            if not DRY_RUN:
                print("\nLIVE EMAIL MODE")
                print("Real emails may be sent to the matched recipients.")
                approval = input(
                    "Type SEND to approve this execution: "
                )

                if approval.strip() != "SEND":
                    print("Execution cancelled. No emails were sent.")
                    logging.warning("Live email execution cancelled.")
                    return

            # 6. Process matched reminders
            for _, row in data.iterrows():

                name = row.get("contact_name", "User")
                email = row["email"]

                template_path = os.path.join(
                    "templates",
                    f"{row['template_name']}.txt",
                )

                if not os.path.exists(template_path):
                    print(f"Missing template: {template_path}")

                    results.append([
                        name,
                        email,
                        row["task"],
                        "MISSING TEMPLATE",
                        datetime.now(),
                    ])

                    continue

                with open(
                    template_path,
                    "r",
                    encoding="utf-8",
                ) as file:
                    template = file.read()

                # Personalize email
                body = template.replace(
                    "{{name}}",
                    str(name),
                )

                body = body.replace(
                    "{{task}}",
                    str(row["reminder_text"]),
                )

                subject = f"Reminder: {row['task']}"

                status = send_email(
                    email,
                    name,
                    subject,
                    body,
                )

                results.append([
                    name,
                    email,
                    row["task"],
                    status,
                    datetime.now(),
                ])

        # 7. Generate execution report
        report = pd.DataFrame(
            results,
            columns=[
                "Name",
                "Email",
                "Task",
                "Status",
                "Time",
            ],
        )

        report.to_csv(REPORT_PATH, index=False)

        print("\nExecution report generated successfully.")
        print("Report location:", REPORT_PATH)

        logging.info("Automation execution completed.")

    except Exception as error:

        logging.error(f"ENGINE ERROR: {error}")
        print(f"\nERROR: {error}")
        print("No further emails will be processed.")


# ---------------- RUN SYSTEM ----------------

if __name__ == "__main__":

    mode = "DRY RUN" if DRY_RUN else "LIVE"

    print("=" * 45)
    print("EMAIL AUTOMATION SYSTEM")
    print("Execution Mode:", mode)
    print("=" * 45)

    automation_engine()

    print("\nExecution Completed.")
