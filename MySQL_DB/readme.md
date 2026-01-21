# Database-Backed Cloud App: Support Tickets

**Project 2 – User Access & Database Troubleshooting**

This project demonstrates setting up a **MySQL database server on AWS EC2**, connecting it to a **Python application**, and simulating **real-world support and troubleshooting scenarios**.

---

## Features Implemented

- MySQL database setup on EC2
- Database `support_db` with table `tickets`
- Created limited user `support_user` for app access
- Python script (`app.py`) connects to database, inserts, and reads tickets
- Simulated errors: wrong password, permission denied, service stopped
- Troubleshooting and restoring functionality

---

## Tech Stack

- **AWS EC2** (Linux)
- **MySQL 8**
- **Python 3**
- **Security Groups & Linux permissions**

---

## How to Run

1. Install Python 3 and `mysql-connector-python`:

```bash
sudo dnf install python3-pip -y
pip3 install mysql-connector-python
