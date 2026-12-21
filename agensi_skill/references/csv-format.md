
# Email Automation CSV Format

The workflow uses two CSV files.

## 1. contacts.csv

| Column | Required | Description |
|---|---|---|
| name | Yes | Recipient name |
| email | Yes | Recipient email address |

Example:

name,email
Aman,aman@example.com
Priya,priya@example.com

## 2. reminders.csv

| Column | Required | Description |
|---|---|---|
| name | Yes | Recipient name |
| email | Yes | Recipient email |
| task | Yes | Reminder task |
| scheduled_date | Yes | Scheduled date |
| scheduled_time | Yes | Scheduled time |
| template_name | Yes | Email template name |
| reminder_text | Yes | Reminder message |

Date format: YYYY-MM-DD

Time format: HH:MM (24-hour format)

Example:

name,email,task,scheduled_date,scheduled_time,template_name,reminder_text
Aman,aman@example.com,Project Review,2026-12-22,10:00,reminder,Review the project
Priya,priya@example.com,Submit Report,2026-12-22,15:00,reminder,Submit the report

## Important Notes

- Use fictional data when testing.
- Do not upload real customer information to public repositories.
- Invalid dates, times, and email addresses are rejected.
- Duplicate reminder entries are rejected.
- Future reminders remain scheduled until their due date and time.
- Successfully sent reminders are recorded in the output history.
