
import json
import os
import tkinter as tk
from tkinter import ttk, messagebox

FILE_NAME = "expenses.json"


def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        return []

    except (OSError, json.JSONDecodeError):
        messagebox.showerror(
            "File Error",
            "Could not read expenses.json."
        )
        return []


def calculate_statistics(expenses):
    total = sum(float(item.get("amount", 0)) for item in expenses)
    count = len(expenses)
    average = total / count if count else 0

    highest = max(
        (float(item.get("amount", 0)) for item in expenses),
        default=0
    )

    return total, count, average, highest


def create_stat_card(parent, title, value):
    card = ttk.LabelFrame(parent, text=title, padding=20)
    label = ttk.Label(
        card,
        text=value,
        font=("Arial", 20, "bold")
    )
    label.pack(pady=10)
    return card, label


def refresh_dashboard():
    expenses = load_expenses()
    total, count, average, highest = calculate_statistics(expenses)

    total_value.config(text=f"₹{total:.2f}")
    count_value.config(text=str(count))
    average_value.config(text=f"₹{average:.2f}")
    highest_value.config(text=f"₹{highest:.2f}")


root = tk.Tk()
root.title("Expense Tracker Dashboard")
root.geometry("650x400")

heading = ttk.Label(
    root,
    text="Personal Expense Dashboard",
    font=("Arial", 18, "bold")
)
heading.pack(pady=20)

cards_frame = ttk.Frame(root, padding=10)
cards_frame.pack(fill="both", expand=True)

total_card, total_value = create_stat_card(
    cards_frame, "Total Spending", "₹0.00"
)
count_card, count_value = create_stat_card(
    cards_frame, "Number of Expenses", "0"
)
average_card, average_value = create_stat_card(
    cards_frame, "Average Expense", "₹0.00"
)
highest_card, highest_value = create_stat_card(
    cards_frame, "Highest Expense", "₹0.00"
)

total_card.grid(row=0, column=0, padx=8, pady=8, sticky="nsew")
count_card.grid(row=0, column=1, padx=8, pady=8, sticky="nsew")
average_card.grid(row=1, column=0, padx=8, pady=8, sticky="nsew")
highest_card.grid(row=1, column=1, padx=8, pady=8, sticky="nsew")

cards_frame.columnconfigure(0, weight=1)
cards_frame.columnconfigure(1, weight=1)
cards_frame.rowconfigure(0, weight=1)
cards_frame.rowconfigure(1, weight=1)

ttk.Button(
    root,
    text="Refresh Statistics",
    command=refresh_dashboard
).pack(pady=10)

refresh_dashboard()
root.mainloop()
