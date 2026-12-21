
import csv
import re
import sys
from datetime import datetime
from pathlib import Path

REQUIRED_COLUMNS = {
    "contacts": {"name", "email"},
    "reminders": {
        "name",
        "email",
        "task",
        "scheduled_date",
        "scheduled_time",
        "template_name",
        "reminder_text",
    },
}

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
TIME_PATTERN = re.compile(r"^(?:[01]\d|2[0-3]):[0-5]\d$")


def validate_csv(csv_path, dataset_type):
    if dataset_type not in REQUIRED_COLUMNS:
        raise ValueError("Dataset type must be contacts or reminders.")

    path = Path(csv_path)

    if not path.is_file():
        raise FileNotFoundError(f"CSV file not found: {path}")

    valid_records = []
    invalid_records = []

    seen_emails = set()
    seen_reminders = set()

    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file is empty or has no header.")

        reader.fieldnames = [
            (field or "").strip().lower()
            for field in reader.fieldnames
        ]

        required = REQUIRED_COLUMNS[dataset_type]
        missing = required - set(reader.fieldnames)

        if missing:
            raise ValueError(
                "Missing required columns: "
                + ", ".join(sorted(missing))
            )

        for row_number, row in enumerate(reader, start=2):
            errors = []

            record = {
                key: (value or "").strip()
                for key, value in row.items()
                if key is not None
            }

            for column in required:
                if not record.get(column):
                    errors.append(f"Missing {column}")

            email = record.get("email", "").lower()

            if email and not EMAIL_PATTERN.fullmatch(email):
                errors.append("Invalid email address")

            if dataset_type == "contacts":
                if email and email in seen_emails:
                    errors.append("Duplicate email address")

                if email:
                    seen_emails.add(email)

            elif dataset_type == "reminders":
                scheduled_date = record.get("scheduled_date", "")
                scheduled_time = record.get("scheduled_time", "")

                reminder_key = (
                    email,
                    record.get("task", "").lower(),
                    scheduled_date,
                    scheduled_time,
                )

                if all(reminder_key) and reminder_key in seen_reminders:
                    errors.append("Duplicate reminder entry")

                if all(reminder_key):
                    seen_reminders.add(reminder_key)

                if scheduled_date:
                    try:
                        datetime.strptime(scheduled_date, "%Y-%m-%d")
                    except ValueError:
                        errors.append(
                            "Invalid scheduled_date; expected YYYY-MM-DD"
                        )

                if scheduled_time and not TIME_PATTERN.fullmatch(
                    scheduled_time
                ):
                    errors.append(
                        "Invalid scheduled_time; expected HH:MM"
                    )

            if errors:
                invalid_records.append({
                    "row": row_number,
                    "errors": errors,
                    "record": record,
                })
            else:
                valid_records.append(record)

    return {
        "total": len(valid_records) + len(invalid_records),
        "valid_count": len(valid_records),
        "invalid_count": len(invalid_records),
        "valid_records": valid_records,
        "invalid_records": invalid_records,
    }


def validate_contacts(csv_path):
    return validate_csv(csv_path, "contacts")


def validate_reminders(csv_path):
    return validate_csv(csv_path, "reminders")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(
            "Usage: python validate_contacts.py "
            "<contacts.csv|reminders.csv> <contacts|reminders>"
        )
        sys.exit(1)

    try:
        result = validate_csv(sys.argv[1], sys.argv[2])

        print("\nEMAIL DATA VALIDATION REPORT")
        print("-" * 35)
        print("Total records:", result["total"])
        print("Valid records:", result["valid_count"])
        print("Invalid records:", result["invalid_count"])

        for record in result["invalid_records"]:
            print(
                f"Row {record['row']}: "
                + ", ".join(record["errors"])
            )

    except (OSError, ValueError) as error:
        print("Validation error:", error)
        sys.exit(1)
