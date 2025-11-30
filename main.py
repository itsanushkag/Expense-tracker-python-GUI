import csv
import os
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt

EXPENSE_FILE = "expenses.csv"


def init_file():
    """Create the CSV file with header if it doesn't exist."""
    if not os.path.exists(EXPENSE_FILE):
        with open(EXPENSE_FILE, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["date", "amount", "category", "description"])


def add_expense_entry(date, amount, category, description=""):
    """Core logic to add an expense (used by CLI and GUI)."""
    init_file()

    with open(EXPENSE_FILE, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([date, amount, category, description])


def add_expense_cli():
    """CLI version: ask user for expense details and save them."""
    # date input
    date_str = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if date_str == "":
        date = datetime.today().date().isoformat()
    else:
        try:
            date = datetime.strptime(date_str, "%Y-%m-%d").date().isoformat()
        except ValueError:
            print("❌ Invalid date format. Use YYYY-MM-DD. Try again.")
            return

    # amount input
    amount_str = input("Enter amount: ").strip()
    try:
        amount = float(amount_str)
        if amount <= 0:
            print("❌ Amount should be positive.")
            return
    except ValueError:
        print("❌ Invalid amount. Enter a number.")
        return

    category = input("Enter category (e.g., Food, Travel, Shopping): ").strip()
    if category == "":
        category = "Other"

    description = input("Enter description (optional): ").strip()

    add_expense_entry(date, amount, category, description)
    print("✅ Expense added successfully!\n")


def load_expenses():
    """Load expenses from CSV into a pandas DataFrame."""
    if not os.path.exists(EXPENSE_FILE):
        print("⚠️ No expenses found yet.")
        return None

    try:
        df = pd.read_csv(EXPENSE_FILE)
        if df.empty:
            print("⚠️ Expense file is empty.")
            return None
        return df
    except Exception as e:
        print("❌ Error reading expenses:", e)
        return None


def get_summary():
    """
    Return summary data instead of printing:
    total_spent, num_entries, category_totals (Series)
    """
    df = load_expenses()
    if df is None:
        return None, None, None

    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df = df.dropna(subset=["amount"])

    total_spent = df["amount"].sum()
    num_entries = len(df)
    category_totals = df.groupby("category")["amount"].sum()

    return total_spent, num_entries, category_totals


def view_summary_cli():
    """CLI version of summary (prints to terminal)."""
    total_spent, num_entries, category_totals = get_summary()
    if total_spent is None:
        return

    print("\n====== Summary ======")
    print(f"Total entries      : {num_entries}")
    print(f"Total amount spent : {total_spent:.2f}")

    print("\nAmount spent by category:")
    for cat, amt in category_totals.items():
        print(f" - {cat}: {amt:.2f}")
    print("=====================\n")


def show_category_chart():
    """Display a bar chart of total amount spent per category."""
    total_spent, num_entries, category_totals = get_summary()
    if total_spent is None or category_totals is None or category_totals.empty:
        print("⚠️ No data to plot.")
        return

    plt.figure()
    plt.bar(category_totals.index, category_totals.values)
    plt.xlabel("Category")
    plt.ylabel("Total Amount Spent")
    plt.title("Expenses by Category")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def show_menu():
    print("====== Expense Tracker (CLI) ======")
    print("1. Add Expense")
    print("2. View Summary")
    print("3. Show Category Chart")
    print("4. Exit")
    print("=============================")


def main():
    init_file()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_expense_cli()
        elif choice == "2":
            view_summary_cli()
        elif choice == "3":
            show_category_chart()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
