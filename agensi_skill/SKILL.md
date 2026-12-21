
---
name: email-followup-automation
description: >
  Manage customer email reminders and follow-ups using
  validated contacts and reminder CSV files, scheduled
  execution, duplicate prevention, dry-run protection,
  and execution reports.
  Use when users need to prepare, validate, or manage
  scheduled email follow-ups.
---

# Email Follow-up Automation

## Purpose

Manage customer reminders and email follow-ups through
a structured Python automation workflow.

## Step 1: Understand the request

Identify:
- Purpose of the reminder
- Target recipients
- Scheduled date and time
- Required message content

## Step 2: Validate input files

The system uses two CSV files.

### contacts.csv

Required columns:
- name
- email

### reminders.csv

Required columns:
- name
- email
- task
- scheduled_date
- scheduled_time
- template_name
- reminder_text

Validation includes:
- Required columns and values
- Email address format
- Duplicate contact email detection
- Duplicate reminder detection
- Date format: YYYY-MM-DD
- Time format: HH:MM

Invalid records must be reported, not silently discarded.

## Step 3: Match and prepare reminders

- Match reminders with contacts using email addresses.
- Identify unmatched recipients.
- Use the requested email template.
- Personalize messages using supplied information.
- Never invent customer information.

## Step 4: Schedule reminders

- Compare scheduled date and time with the current date and time.
- Process reminders only when they are due.
- Keep future reminders pending.
- Skip reminders already recorded as successfully sent.

## Step 5: Execute safely

- DRY_RUN must remain enabled by default.
- Live sending requires explicit authorization.
- Never expose passwords or credentials.
- Record successful sends in the sent-reminder history.
- Do not claim that a simulated email was sent.

## Step 6: Generate reports

Generate outputs/report.csv with execution statuses.

Report:
- Total reminders
- Due and scheduled reminders
- Successfully sent reminders
- Failed reminders
- Previously sent reminders
- Unmatched contacts

## Safety Rules

- Never send unsolicited bulk emails.
- Never bypass user approval.
- Protect customer information.
- Never expose credentials.
- Respect unsubscribe and suppression requests.
- Do not guarantee exactly-once email delivery.
- Windows Task Scheduler requires the computer to be available for execution.
