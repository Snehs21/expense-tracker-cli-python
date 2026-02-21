
import csv
import os
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = "data/expenses.csv"
CHART_DIR = "charts"

# Ensure folders exist
os.makedirs("data", exist_ok=True)
os.makedirs(CHART_DIR, exist_ok=True)

# Create CSV file if not exists
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["date", "category", "amount", "type"])


def add_entry():
    date = input("Enter date (YYYY-MM-DD): ")
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("❌ Invalid date format")
        return

    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    entry_type = input("Type (income/expense): ").lower()

    if entry_type not in ["income", "expense"]:
        print("❌ Type must be income or expense")
        return

    with open(DATA_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, entry_type])

    print("✅ Entry added successfully")


def monthly_summary():
    df = pd.read_csv(DATA_FILE)
    if df.empty:
        print("No data available")
        return

    df["date"] = pd.to_datetime(df["date"])
    df["month"] = df["date"].dt.to_period("M")

    summary = df.groupby(["month", "type"])["amount"].sum().unstack(fill_value=0)
    summary["Savings"] = summary.get("income", 0) - summary.get("expense", 0)

    print("\n📊 Monthly Summary")
    print(summary)


def export_csv():
    df = pd.read_csv(DATA_FILE)
    df.to_csv("monthly_report.csv", index=False)
    df.to_excel("monthly_report.xlsx", index=False)
    print("✅ Exported to CSV and Excel")


def export_chart():
    df = pd.read_csv(DATA_FILE)
    if df.empty:
        print("No data available")
        return

    totals = df.groupby("type")["amount"].sum()
    totals.plot(kind="bar", title="Income vs Expense")

    chart_path = os.path.join(CHART_DIR, "income_vs_expense.png")
    plt.savefig(chart_path)
    plt.close()

    print(f"📈 Chart saved to {chart_path}")


def menu():
    while True:
        print("\n--- Expense Tracker CLI ---")
        print("1. Add Entry")
        print("2. View Monthly Summary")
        print("3. Export Data to CSV / Excel")
        print("4. Export Chart")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_entry()
        elif choice == "2":
            monthly_summary()
        elif choice == "3":
            export_csv()
        elif choice == "4":
            export_chart()
        elif choice == "5":
            print("👋 Exiting...")
            break
        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    menu()