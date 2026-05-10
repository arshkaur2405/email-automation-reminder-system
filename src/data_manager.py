# src/data_manager.py

import pandas as pd
import os


class DataManager:

    def __init__(self, contacts_path="data/contacts.csv", reminders_path="data/reminders.csv"):
        self.contacts_path = contacts_path
        self.reminders_path = reminders_path

    # ---------------- LOAD CONTACTS ----------------
    def load_contacts(self):
        try:
            if not os.path.exists(self.contacts_path):
                raise FileNotFoundError(f"{self.contacts_path} not found")

            contacts = pd.read_csv(self.contacts_path)

            # basic validation
            required_cols = {"name", "email"}
            if not required_cols.issubset(contacts.columns):
                raise ValueError("Contacts CSV must have 'name' and 'email' columns")

            return contacts

        except Exception as e:
            print(f"[ERROR] Loading contacts failed: {e}")
            return pd.DataFrame()

    # ---------------- LOAD REMINDERS ----------------
    def load_reminders(self):
        try:
            if not os.path.exists(self.reminders_path):
                raise FileNotFoundError(f"{self.reminders_path} not found")

            reminders = pd.read_csv(self.reminders_path)

            # required columns check
            required_cols = {"name", "email", "task"}
            if not required_cols.issubset(reminders.columns):
                raise ValueError("Reminders CSV must have 'name', 'email', 'task'")

            return reminders

        except Exception as e:
            print(f"[ERROR] Loading reminders failed: {e}")
            return pd.DataFrame()

    # ---------------- GET CONTACT BY EMAIL ----------------
    def get_contact(self, email, contacts_df):
        result = contacts_df[contacts_df["email"] == email]
        if not result.empty:
            return result.iloc[0].to_dict()
        return None
    # ...