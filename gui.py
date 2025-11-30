import tkinter as tk
from tkinter import messagebox
from datetime import datetime

from main import add_expense_entry, get_summary, show_category_chart, init_file


def add_expense_gui():
    """Handle Add Expense button in GUI."""
    date_str = date_entry.get().strip()
    amount_str = amount_entry.get().strip()
    category = category_entry.get().strip()
    description = desc_entry.get().strip()

    if date_str == "":
        date_str = datetime.today().date().isoformat()
    else:
        try:
            # validate date
            datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "Invalid date format. Use YYYY-MM-DD.")
            return

    try:
        amount = float(amount_str)
        if amount <= 0:
            messagebox.showerror("Error", "Amount should be positive.")
            return
    except ValueError:
        messagebox.showerror("Error", "Invalid amount. Enter a number.")
        return

    if category == "":
        category = "Other"

    add_expense_entry(date_str, amount, category, description)
    messagebox.showinfo("Success", "Expense added successfully!")

    # clear fields
    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)


def show_summary_gui():
    """Show summary in a popup."""
    total_spent, num_entries, category_totals = get_summary()
    if total_spent is None:
        messagebox.showinfo("Summary", "No expenses found yet.")
        return

    text = []
    text.append(f"Total entries: {num_entries}")
    text.append(f"Total amount spent: {total_spent:.2f}")
    text.append("")
    text.append("Amount spent by category:")
    for cat, amt in category_totals.items():
        text.append(f" - {cat}: {amt:.2f}")

    messagebox.showinfo("Summary", "\n".join(text))


def show_chart_gui():
    """Just call the existing Matplotlib chart function."""
    show_category_chart()


# ============ MAIN WINDOW SETUP ============

init_file()  # make sure CSV exists

root = tk.Tk()
root.title("Expense Tracker")
root.geometry("400x350")

# Date
date_label = tk.Label(root, text="Date (YYYY-MM-DD):")
date_label.pack(anchor="w", padx=10, pady=(10, 0))
date_entry = tk.Entry(root)
date_entry.pack(fill="x", padx=10)
# default: today
date_entry.insert(0, datetime.today().date().isoformat())

# Amount
amount_label = tk.Label(root, text="Amount:")
amount_label.pack(anchor="w", padx=10, pady=(10, 0))
amount_entry = tk.Entry(root)
amount_entry.pack(fill="x", padx=10)

# Category
category_label = tk.Label(root, text="Category:")
category_label.pack(anchor="w", padx=10, pady=(10, 0))
category_entry = tk.Entry(root)
category_entry.pack(fill="x", padx=10)

# Description
desc_label = tk.Label(root, text="Description (optional):")
desc_label.pack(anchor="w", padx=10, pady=(10, 0))
desc_entry = tk.Entry(root)
desc_entry.pack(fill="x", padx=10)

# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=20)

add_btn = tk.Button(btn_frame, text="Add Expense", command=add_expense_gui)
add_btn.grid(row=0, column=0, padx=5)

summary_btn = tk.Button(btn_frame, text="View Summary", command=show_summary_gui)
summary_btn.grid(row=0, column=1, padx=5)

chart_btn = tk.Button(btn_frame, text="Show Category Chart", command=show_chart_gui)
chart_btn.grid(row=0, column=2, padx=5)

root.mainloop()
