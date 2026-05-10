📧 Email Automation & Reminder System
🚀 Project Overview

The Email Automation & Reminder System is a Python-based automation project that sends personalized emails based on scheduled reminders stored in CSV files. It also provides a Streamlit dashboard to visualize email delivery reports, logs, and performance metrics.

This project simulates real-world business automation workflows used in HR, operations, sales follow-ups, and productivity systems.

🎯 Problem Statement

Companies often need to:

Send repetitive reminder emails
Follow up with users or employees
Track email delivery status
Automate scheduling tasks

Doing this manually is time-consuming and error-prone.

This project solves that using Python automation + scheduling + dashboard visualization.

💡 Key Features
📩 Automated email sending (SMTP)
⏰ Scheduled reminders system
📂 CSV-based contact management
🧾 Email templates with personalization
📊 Streamlit dashboard with analytics
📈 Success/Failure tracking
📝 Logging system for monitoring
🧪 DRY RUN mode (safe testing)
📄 Auto-generated reports (CSV)
🛠 Tech Stack
Python 🐍
Pandas 📊
SMTP (Email Automation) 📧
Schedule ⏰
Streamlit 📈
Plotly 📉
Logging 🧾
CSV Files 📂
📁 Project Structure
Email-Automation-Reminder-System/
│
├── data/                   # Input CSV files (contacts, reminders)
│
├── templates/              # Email templates (txt/html)
│
├── src/                    # Core backend modules
│   ├── __init__.py         # Package marker (IMPORTANT FIX)
│   ├── config.py           # Environment variables loader
│   ├── mail_utils.py       # SMTP email sending logic
│   ├── data_manager.py     # Data processing (Pandas logic)
│
├── outputs/                # Generated reports (CSV)
│
├── logs/                   # Application logs
│
├── images/                 # Screenshots for GitHub README
│
├── docs/                   # Documentation / advanced guides
│
├── main.py                 # Entry point (automation engine)
├── app.py                  # Streamlit dashboard (UI layer)
├── requirements.txt       # Dependencies
├── README.md               # Project documentation
│
├── .env                    # (LOCAL ONLY - DO NOT PUSH)
├── .env.example            # Public template for setup
├── .gitignore              # Ignore rules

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

👉 Use Gmail App Password, not normal password.

▶️ How to Run Project
1️⃣ Run Email Automation
python main.py
2️⃣ Run Dashboard
streamlit run app.py
🧪 DRY RUN Mode

To test without sending real emails:

DRY_RUN=True

✔ Emails will be simulated
✔ No real email is sent
✔ Safe for testing

📊 Sample Output
Console Output
System Started | Mode: DRY RUN
Loaded Contacts: 10
Loaded Reminders: 10
[DRY RUN] Email → John Doe
Report generated successfully
Dashboard Features
Total emails sent
Success vs failure chart
Task distribution graph
Execution logs viewer
Downloadable report
📸 Screenshots

Add screenshots inside /images folder:

Dashboard UI
Terminal output
Report CSV
📌 Learning Outcomes

This project demonstrates:

Python automation workflows
Email system integration
Scheduling jobs
Data handling using Pandas
Dashboard creation using Streamlit
Real-world system design thinking

🔥 Future Improvements
AI-generated email content
Database integration (SQLite/MySQL)
Real-time scheduler (Celery)
Authentication system
Cloud deployment (Streamlit Cloud / AWS)
