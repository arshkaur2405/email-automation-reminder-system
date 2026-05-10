# src/mail_utils.py

import smtplib
import os
from email.message import EmailMessage
import logging


class MailUtils:

    def __init__(self):
        self.sender_email = os.getenv("EMAIL_USER")
        self.sender_password = os.getenv("EMAIL_PASS")

    # ---------------- CREATE EMAIL MESSAGE ----------------
    def create_email(self, to_email, subject, body):
        msg = EmailMessage()
        msg["From"] = self.sender_email
        msg["To"] = to_email
        msg["Subject"] = subject
        msg.set_content(body)
        return msg

    # ---------------- SEND EMAIL ----------------
    def send_email(self, to_email, subject, body, dry_run=True):

        try:
            if dry_run:
                print("\n[DRY RUN MODE]")
                print(f"To: {to_email}")
                print(f"Subject: {subject}")
                print(f"Body:\n{body}")
                logging.info(f"Dry run email to {to_email}")
                return "SUCCESS (DRY RUN)"

            msg = self.create_email(to_email, subject, body)

            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()

            server.login(self.sender_email, self.sender_password)
            server.send_message(msg)
            server.quit()

            logging.info(f"Email sent to {to_email}")
            return "SUCCESS"

        except Exception as e:
            logging.error(f"Email failed for {to_email}: {e}")
            return "FAILED"

    # ---------------- BULK EMAIL SENDER ----------------
    def send_bulk_emails(self, df, subject, template, dry_run=True):

        results = []

        for _, row in df.iterrows():
            name = row.get("name")
            email = row.get("email")
            task = row.get("task", "")

            personalized_body = template.replace("{{name}}", str(name)).replace("{{task}}", str(task))

            status = self.send_email(email, subject, personalized_body, dry_run)

            results.append({
                "name": name,
                "email": email,
                "status": status
            })

        return results
    # ...