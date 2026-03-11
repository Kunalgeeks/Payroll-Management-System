# 🏢 Payroll Management System

A Command Line Interface (CLI) application built with Python and MySQL to manage employee records and calculate monthly payroll. 

## 🚀 Features
* **Add Employees:** Store Employee ID, Name, Department, and Basic Salary.
* **View Payroll:** Automatically calculates Net Pay (adding HRA/DA and deducting PF).
* **Update Records:** Easily modify an employee's basic salary.
* **Remove Employees:** Delete records securely from the database.

## 🛠️ Technologies Used
* **Language:** Python 3
* **Database:** MySQL
* **Connector:** `mysql-connector-python`

## ⚙️ How to Run
1. Import the `payroll_db.sql` file into your MySQL server to set up the database and table.
2. Open `main.py` and update the `password` variable to match your local MySQL root password.
3. Run the script:
   ```bash
   python main.py
