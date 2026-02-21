
📌 Overview

Expense Tracker CLI is a Python-based command-line application that helps users track their income and expenses, store records persistently, and generate monthly summaries and reports.
The project demonstrates real-world usage of file handling, date processing, data aggregation, and visualization.

🚀 Features

Add income and expense entries

Fields: date, category, amount, type (income/expense)

Persistent storage using CSV

Monthly income vs expense summary

Export data to CSV and Excel

Export bar chart as image (PNG)

Menu-driven CLI interface

🛠️ Tech Stack

Python 3

pandas

matplotlib

csv

datetime

📂 Project Structure
expense-tracker-cli/
│
├── data/
│   └── expenses.csv
│
├── charts/
│   └── income_vs_expense.png
│
├── expense_tracker.py
├── requirements.txt
└── README.md
CLI OPTIONS
1. Add Entry
2. View Monthly Summary
3. Export Data to CSV / Excel
4. Export Chart
5. Exit

SAMPLE OUTPUT
📊 Monthly Summary
type     expense  income  Savings
month
2026-02    4200    12000     7800
   
