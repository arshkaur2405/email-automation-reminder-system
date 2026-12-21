
---
name: email-followup-automation
description: >
  Manage customer email reminders and follow-ups using
  validated contacts and reminder CSV files, personalized
  email drafts, explicit approval, and execution reports.
  Use when users need to prepare, review, validate, or
  manage scheduled email follow-ups.
---

# Email Follow-up Automation

## Purpose

Help users manage customer reminders and email follow-ups
using a structured and safe workflow.

## Step 1: Understand the request

Identify:
- Purpose of the email
- Target recipients
- Reminder schedule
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
- scheduled_time
- template_name
- reminder_text

Validate:
- Required columns and values
- Email address format
- Duplicate email addresses within each file
- Scheduled time in HH:MM format
- Matching contacts and reminders

Never silently discard invalid records.

## Step 3: Prepare email drafts

- Match records using email addresses.
- Load the requested email template.
- Personalize the message using supplied information.
- Display the recipient, subject, and message.
- Never invent customer information.

## Step 4: Request approval

Before live sending:
- Display the messages for review.
- Show recipient count.
- Require explicit user approval.

No approval means no live email sending.

## Step 5: Execute approved actions

- Dry-run mode must be enabled by default.
- Use only authorized email accounts and tools.
- Never expose passwords or credentials.
- Do not send duplicate reminders.
- Respect opt-out requests.

## Step 6: Report results

Report:
- Records processed
- Emails simulated
- Emails actually sent
- Failed emails
- Skipped records
- Pending reminders

Never report a simulated email as sent.

## Safety Rules

- Never send unsolicited bulk emails.
- Never bypass user approval.
- Never claim delivery without confirmation.
- Protect customer personal information.
- Never expose credentials.
- Respect unsubscribe and suppression requests.
