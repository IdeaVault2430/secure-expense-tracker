# 🔐 Secure Expense Tracker (Python)

A modular, secure, CLI-based Expense Tracker built in Python with user authentication, per-user encrypted-style storage, analytics, charts, idle session timeout, and desktop notifications.

This project demonstrates clean architecture, modular design, data processing, visualization, and session security controls.

---

## 🚀 Features

- 👤 User Registration & Login
- 🔒 Password hashing & credential validation
- 💾 Per-user CSV data storage
- ➕ Add / View / Search / Edit / Delete expenses
- 📊 Monthly summary & category breakdown
- 📈 Charts (Pie + Daily Bar) using matplotlib
- 📦 CSV export for reports
- ⏰ Idle session timeout with auto logout
- 🔔 Desktop notifications (plyer)
- 🧵 Background reminder thread
- 🧱 Modular architecture design

---

## 🧩 Module Structure

main.py → Controller / Menu Flow
auth.py → Registration & Login
expense.py → CRUD operations
storage.py → CSV read/write layer
reports.py → Analytics & charts
session.py → Timers, reminders, notifications
utils.py → helpers (hashing, sound, formatting)
config.py → settings & limits

data/ → per-user CSV files
screenshots/ → project proof images
diagrams/ → architecture & design diagrams

yaml
Copy code

---

## 🛠 Requirements

- Python 3.10+
- pandas
- matplotlib
- plyer
- tabulate

Install:

```bash
pip install -r requirements.txt
▶ Run
bash
Copy code
python main.py 
```
📊 Analytics Included
Monthly totals

Average spend

Largest expense

Category aggregation

Budget threshold alerts

Category pie chart

Daily spending bar chart

🔐 Security Controls
Password hashing

Credential validation

Per-user isolated files

Idle timeout auto logout

Countdown exit protection

Background reminder thread

Desktop notification alerts

🧪 Tested Scenarios
Registration + login

Multi-user data isolation

CRUD expense flow

Chart rendering

CSV export

Idle timeout trigger

Desktop notification trigger

📸 Screenshots
See /screenshots folder for:

login success

add expense

reports

charts

idle timeout

desktop notification

🧠 Concepts Demonstrated
Modular architecture

Separation of concerns

CSV data layer abstraction

pandas aggregation

matplotlib visualization

threading

session lifecycle control

CLI UX design

📌 Version
v1.0 — Secure Expense Tracker