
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
SENT_HISTORY_PATH = "outputs/sent_reminders.csv"

HISTORY_COLUMNS = [
    "email",
    "task",
    "scheduled_date",
    "scheduled_time",
]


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


# ---------------- SENT HISTORY ----------------

def load_sent_history():

    if not os.path.exists(SENT_HISTORY_PATH):
        return set()

    if os.path.getsize(SENT_HISTORY_PATH) == 0:
        return set()

    history = pd.read_csv(SENT_HISTORY_PATH)

    if not set(HISTORY_COLUMNS).issubset(history.columns):
        raise ValueError(
            "Sent history file has an invalid structure. "
            "Processing stopped to prevent duplicate emails."
        )

    sent_keys = set()

    for _, row in history.iterrows():
        sent_keys.add((
            str(row["email"]).strip().lower(),
            str(row["task"]).strip().lower(),
            str(row["scheduled_date"]).strip(),
            str(row["scheduled_time"]).strip(),
        ))

    return sent_keys


def make_reminder_key(row):

    return (
        str(row["email"]).strip().lower(),
        str(row["task"]).strip().lower(),
        str(row["scheduled_date"]).strip(),
        str(row["scheduled_time"]).strip(),
    )


def record_successful_send(row):

    history_record = pd.DataFrame([{
        "email": str(row["email"]).strip().lower(),
        "task": str(row["task"]).strip(),
        "scheduled_date": str(row["scheduled_date"]).strip(),
        "scheduled_time": str(row["scheduled_time"]).strip(),
    }])

    file_exists = (
        os.path.exists(SENT_HISTORY_PATH)
        and os.path.getsize(SENT_HISTORY_PATH) > 0
    )

    history_record.to_csv(
        SENT_HISTORY_PATH,
        mode="a",
        header=not file_exists,
        index=False,
    )


# ---------------- CORE AUTOMATION ENGINE ----------------

def automation_engine():

    results = []

    try:
        # 1. Validate input files
        contacts_result, reminders_result = validate_input_files()

        # 2. Load validated records
        contacts = pd.DataFrame(contacts_result["valid_records"])
        reminders = pd.DataFrame(reminders_result["valid_records"])

        if contacts.empty or reminders.empty:
            print("No contacts or reminders available.")
            return

        # 3. Load successful-send history
        sent_keys = load_sent_history()

        # 4. Match reminders with contacts
        contacts = contacts.rename(
            columns={"name": "contact_name"}
        )

        reminders = reminders.rename(
            columns={"name": "reminder_name"}
        )

        data = pd.merge(
            reminders,
            contacts,
            on="email",
            how="left",
            indicator=True,
        )

        unmatched = data[data["_merge"] != "both"]

        data = data[data["_merge"] == "both"].copy()
        data = data.drop(columns=["_merge"])

        print("\nDATA SUMMARY")
        print("Loaded contacts:", len(contacts))
        print("Loaded reminders:", len(reminders))
        print("Matched reminders:", len(data))
        print("Unmatched reminders:", len(unmatched))

        # 5. Identify reminders that are due
        current_time = datetime.now()
        due_reminders = []

        for _, row in data.iterrows():

            scheduled_datetime = datetime.strptime(
                f"{row['scheduled_date']} {row['scheduled_time']}",
                "%Y-%m-%d %H:%M",
            )

            if make_reminder_key(row) in sent_keys:
                results.append([
                    row["contact_name"],
                    row["email"],
                    row["task"],
                    "ALREADY SENT",
                    current_time,
                ])

            elif scheduled_datetime > current_time:
                results.append([
                    row["contact_name"],
                    row["email"],
                    row["task"],
                    "SCHEDULED",
                    current_time,
                ])

            else:
                due_reminders.append(row)

        # 6. Report unmatched contacts
        for _, row in unmatched.iterrows():
            results.append([
                row.get("reminder_name", ""),
                row.get("email", ""),
                row.get("task", ""),
                "NO MATCHING CONTACT",
                current_time,
            ])

        print("\nSCHEDULING SUMMARY")
        print("Due reminders:", len(due_reminders))
        print("Future reminders:", sum(
            1 for result in results if result[3] == "SCHEDULED"
        ))
        print("Previously sent:", sum(
            1 for result in results if result[3] == "ALREADY SENT"
        ))

        # 7. Ask approval only when live emails are due
        if due_reminders and not DRY_RUN:

            print("\nLIVE EMAIL MODE")
            print("Real emails may be sent to recipients.")

            approval = input(
                "Type SEND to approve this execution: "
            )

            if approval.strip() != "SEND":
                print("Execution cancelled. No emails were sent.")

                for row in due_reminders:
                    results.append([
                        row["contact_name"],
                        row["email"],
                        row["task"],
                        "CANCELLED",
                        current_time,
                    ])

                due_reminders = []

        # 8. Process due reminders
        for row in due_reminders:

            name = row["contact_name"]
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

            # Only successful real sends enter permanent history
            if status == "SENT":
                record_successful_send(row)
                sent_keys.add(make_reminder_key(row))

        # 9. Generate execution report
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

        print("\nEXECUTION SUMMARY")
        print("Report generated:", REPORT_PATH)
        print("Execution mode:", "DRY RUN" if DRY_RUN else "LIVE")

        logging.info("Automation execution completed.")

    except Exception as error:

        logging.exception("ENGINE ERROR")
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
