# 📧 Email Automation & Reminder System

## 🚀 Project Overview

The **Email Automation & Reminder System** is a Python-based automation project that sends scheduled, personalized emails using CSV data and templates. It also includes a **Streamlit dashboard** for visualizing email reports, logs, and system performance.

This project simulates real-world automation systems used in **HR, operations, sales follow-ups, and productivity management tools**.

---

## 🎯 Problem Statement

Many organizations need to:
- Send repetitive reminder emails
- Automate follow-ups and notifications
- Track email delivery status
- Manage scheduled communication

Doing this manually is time-consuming and error-prone.

This project solves that using **Python automation + scheduling + data visualization**.

---

## 💡 Key Features

- 📩 Automated email sending using SMTP
- ⏰ Scheduled reminder system
- 📂 CSV-based contact and task management
- 🧾 Email template personalization
- 📊 Streamlit dashboard with analytics
- 📈 Success and failure tracking
- 📝 Logging system for debugging
- 🧪 DRY RUN mode (safe testing without sending emails)
- 📄 Auto-generated reports (CSV format)

---

## 🛠 Tech Stack

- Python 🐍
- Pandas 📊
- SMTP (Email Automation) 📧
- Schedule ⏰
- Streamlit 📈
- Plotly 📉
- Logging 🧾
- CSV Files 📂

---

## 📁 Project Structure

```text
Email-Automation-Reminder-System/
│
├── data/                
├── templates/
├── src/                  
│   ├── __init__.py
│   ├── config.py
│   ├── mail_utils.py
│   ├── data_manager.py
│
├── outputs/                
├── logs/                   
├── images/                 
├── docs/                
│
├── main.py              
├── app.py                  
├── requirements.txt
├── README.md
├── .env
├── .env.example
├── .gitignore


⚙️ Installation & Setup
1️⃣ Clone Repository
git clone https://github.com/your-username/email-automation-reminder-system.git
cd email-automation-reminder-system
2️⃣ Create Virtual Environment
python -m venv venv

Activate:

Windows

venv\Scripts\activate

Mac/Linux

source venv/bin/activate
3️⃣ Install Dependencies
pip install -r requirements.txt
🔐 Environment Variables

Create a .env file:

EMAIL_USER=your_email@gmail.com
EMAIL_PASS=your_app_password
DRY_RUN=True

👉 Use Gmail App Password (not normal password)

▶️ How to Run Project
1️⃣ Run Automation Engine
python main.py
2️⃣ Run Dashboard
streamlit run app.py
🧪 DRY RUN Mode

Safe testing mode:

DRY_RUN=True

✔ No real emails sent
✔ Logs simulated output
✔ Safe for development

📊 Sample Output
System Started | Mode: DRY RUN
Loaded Contacts: 10
Loaded Reminders: 10
[DRY RUN] Email → John Doe
[DRY RUN] Email → Aman Singh
Report generated successfully

📈 Dashboard Features
Total emails sent
Success vs failure chart
Task distribution graph
Execution logs viewer
Downloadable report

📌 Learning Outcomes

This project demonstrates:

Python automation workflows
Email system integration (SMTP)
Task scheduling
Data handling using Pandas
Dashboard creation using Streamlit
Real-world system design thinking

🔥 Future Improvements
AI-generated email content
Database integration (SQLite/MySQL)
Real-time scheduler (Celery)
Authentication system
Cloud deployment (Streamlit Cloud / AWS)
