# Expense-Tracker
Login-Based Smart Expense Tracker is a Python CLI application that provides secure user authentication and personalized expense tracking. Each user can register, log in, record expenses, calculate monthly totals, generate category-wise summaries, and store data persistently using JSON files.


💰 Login-Based Expense Tracker (Smart CLI Application – Python)
📌 Project Overview

The Login-Based Expense Tracker is a Smart Command Line Interface (CLI) application built using Python.
It allows users to securely register, log in, and manage their personal expenses efficiently.

Each user can:

Add expenses

View all expenses

Calculate monthly totals

View category-wise summary

Save data automatically to file

The system ensures that each user’s data is stored separately and securely using file handling.

🚀 Features

✅ User Registration & Login Authentication
✅ Secure Password Storage (hashed passwords)
✅ Add Expense (Amount, Category, Date, Description)
✅ View All Expenses
✅ Monthly Expense Calculation
✅ Category-wise Expense Summary
✅ Data Stored in JSON File
✅ User-specific Expense Records
✅ Simple & Clean CLI Interface

🛠️ Technologies Used

Python 3

JSON (File Storage)

hashlib (Password Hashing)

os module (File Handling)

CLI-based Interface

📂 Project Structure
login_expense_tracker/
│
├── main.py              # Main application file
├── users.json           # Stores user login credentials
├── expenses.json        # Stores user expense records
└── README.md            # Project documentation
⚙️ How to Run the Project (VS Code)
Step 1: Clone the Repository
git clone <your-github-repo-link>
Step 2: Open in VS Code
cd login_expense_tracker
code .
Step 3: Run the Program
python main.py
🔐 Authentication System

Users must register first.

Passwords are securely stored using hashing.

Only logged-in users can access expense features.

Each user's expenses are stored separately.

📊 Functionalities Explained
➤ Add Expense

User enters:

Amount

Category (Food, Travel, Shopping, etc.)

Date

Description

The expense is saved to the file.

➤ View Expenses

Displays all expenses for the logged-in user.

➤ Monthly Total

Calculates total expenses for a specific month.

➤ Category-wise Summary

Shows total spending per category.

💡 Learning Outcomes

Understanding CLI-based application development

Implementing login authentication in Python

Password hashing for security

JSON file handling

Data structures (Lists & Dictionaries)

Writing modular and clean Python code

Real-world problem-solving approach

🎯 Future Enhancements

Add delete/update expense feature

Add CSV export option

Add graphical report using matplotlib

Convert CLI to GUI using Tkinter

Deploy as a web app using Flask/Django
