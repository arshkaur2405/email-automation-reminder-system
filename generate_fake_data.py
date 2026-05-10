import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

# ---------------- CONFIG ----------------
NUM_CONTACTS = 10
TASKS = [
    "Submit Report",
    "Attend Meeting",
    "Complete Assignment",
    "Pay Fees",
    "Project Review",
    "Send Presentation"
]

TEMPLATES = ["reminder"]

# ---------------- GENERATE CONTACTS ----------------
def generate_contacts(n=10):
    contacts = []

    for _ in range(n):
        name = fake.name()
        email = fake.email()

        contacts.append([name, email])

    df = pd.DataFrame(contacts, columns=["name", "email"])
    df.to_csv("data/contacts.csv", index=False)

    print(f"✅ contacts.csv generated with {n} records")


# ---------------- GENERATE REMINDERS ----------------
def generate_reminders(n=10):
    reminders = []

    contacts = pd.read_csv("data/contacts.csv")

    for _, row in contacts.iterrows():
        task = random.choice(TASKS)

        # random time in HH:MM format
        hour = random.randint(0, 23)
        minute = random.choice([0, 15, 30, 45])
        scheduled_time = f"{hour:02d}:{minute:02d}"

        reminders.append([
            row["name"],
            row["email"],
            task,
            scheduled_time,
            "reminder",
            f"{task} for {row['name']}"
        ])

    df = pd.DataFrame(reminders, columns=[
        "name", "email", "task",
        "scheduled_time", "template_name", "reminder_text"
    ])

    df.to_csv("data/reminders.csv", index=False)

    print(f"✅ reminders.csv generated with {len(reminders)} records")


# ---------------- MAIN ----------------
if __name__ == "__main__":
    print("🚀 Generating fake dataset...")

    generate_contacts(NUM_CONTACTS)
    generate_reminders(NUM_CONTACTS)

    print("🎉 Data generation completed successfully!")