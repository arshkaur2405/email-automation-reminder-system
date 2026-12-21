
import csv

from agensi_skill.scripts.validate_contacts import (
    validate_contacts,
    validate_reminders,
)


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def test_validate_contacts(tmp_path):
    csv_file = tmp_path / "contacts.csv"

    rows = [
        {"name": "Aman", "email": "aman@example.com"},
        {"name": "Priya", "email": "invalid-email"},
        {"name": "Duplicate", "email": "aman@example.com"},
    ]

    write_csv(csv_file, rows)
    result = validate_contacts(csv_file)

    assert result["total"] == 3
    assert result["valid_count"] == 1
    assert result["invalid_count"] == 2


def test_validate_reminders(tmp_path):
    csv_file = tmp_path / "reminders.csv"

    rows = [
        {
            "name": "Aman",
            "email": "aman@example.com",
            "task": "Project Review",
            "scheduled_date": "2026-12-22",
            "scheduled_time": "15:30",
            "template_name": "reminder",
            "reminder_text": "Review the project",
        },
        {
            "name": "Priya",
            "email": "priya@example.com",
            "task": "Submit Report",
            "scheduled_date": "2026-12-22",
            "scheduled_time": "25:90",
            "template_name": "reminder",
            "reminder_text": "Submit the report",
        },
    ]

    write_csv(csv_file, rows)
    result = validate_reminders(csv_file)

    assert result["total"] == 2
    assert result["valid_count"] == 1
    assert result["invalid_count"] == 1
    assert "Invalid scheduled_time; expected HH:MM" in (
        result["invalid_records"][0]["errors"]
    )


def test_invalid_scheduled_date(tmp_path):
    csv_file = tmp_path / "reminders.csv"

    rows = [
        {
            "name": "Aman",
            "email": "aman@example.com",
            "task": "Project Review",
            "scheduled_date": "invalid-date",
            "scheduled_time": "10:00",
            "template_name": "reminder",
            "reminder_text": "Review the project",
        }
    ]

    write_csv(csv_file, rows)
    result = validate_reminders(csv_file)

    assert result["total"] == 1
    assert result["valid_count"] == 0
    assert result["invalid_count"] == 1
    assert "Invalid scheduled_date; expected YYYY-MM-DD" in (
        result["invalid_records"][0]["errors"]
    )


def test_multiple_reminders_for_same_person_are_allowed(tmp_path):
    csv_file = tmp_path / "reminders.csv"

    rows = [
        {
            "name": "Aman",
            "email": "aman@example.com",
            "task": "Project Review",
            "scheduled_date": "2026-12-22",
            "scheduled_time": "10:00",
            "template_name": "reminder",
            "reminder_text": "Review the project",
        },
        {
            "name": "Aman",
            "email": "aman@example.com",
            "task": "Submit Report",
            "scheduled_date": "2026-12-22",
            "scheduled_time": "15:00",
            "template_name": "reminder",
            "reminder_text": "Submit the report",
        },
    ]

    write_csv(csv_file, rows)
    result = validate_reminders(csv_file)

    assert result["total"] == 2
    assert result["valid_count"] == 2
    assert result["invalid_count"] == 0


def test_duplicate_reminder_is_rejected(tmp_path):
    csv_file = tmp_path / "reminders.csv"

    reminder = {
        "name": "Aman",
        "email": "aman@example.com",
        "task": "Project Review",
        "scheduled_date": "2026-12-22",
        "scheduled_time": "10:00",
        "template_name": "reminder",
        "reminder_text": "Review the project",
    }

    rows = [reminder, reminder.copy()]

    write_csv(csv_file, rows)
    result = validate_reminders(csv_file)

    assert result["total"] == 2
    assert result["valid_count"] == 1
    assert result["invalid_count"] == 1
    assert "Duplicate reminder entry" in (
        result["invalid_records"][0]["errors"]
    )
