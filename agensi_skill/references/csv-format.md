
# Customer CSV Format

The initial workflow expects these columns:

| Column | Required | Description |
|---|---|---|
| name | Yes | Customer name |
| email | Yes | Customer email |
| reminder_date | Yes | Reminder date |
| subject | Yes | Email subject |
| body | Yes | Email message |

Date format: YYYY-MM-DD

Example:

name,email,reminder_date,subject,body
Aman,aman@example.com,2027-01-05,Payment Reminder,Please review your pending payment.
Priya,priya@example.com,2027-01-07,Appointment Reminder,Your appointment is approaching.

Use fictional data when testing.

Do not upload real customer information to
the marketplace or public GitHub repository.
..
