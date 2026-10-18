
import json
import os
from datetime import date, datetime

BUDGET_FILE = "budget.json"
EXPENSE_FILE = "expenses.json"

DEFAULT_BUDGET = 5000.0


def load_budget():
    """Load the saved monthly budget."""
    if not os.path.exists(BUDGET_FILE):
        return DEFAULT_BUDGET

    try:
        with open(BUDGET_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        budget = float(data["monthly_budget"])

        if budget <= 0:
            return DEFAULT_BUDGET

        return budget

    except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError):
        return DEFAULT_BUDGET


def save_budget(amount):
    """Save a new monthly budget."""
    amount = float(amount)

    if amount <= 0:
        raise ValueError("Budget must be greater than zero.")

    with open(BUDGET_FILE, "w", encoding="utf-8") as file:
        json.dump({"monthly_budget": amount}, file, indent=4)


def load_expenses():
    """Load expenses and add dates to older records if needed."""
    if not os.path.exists(EXPENSE_FILE):
        return []

    try:
        with open(EXPENSE_FILE, "r", encoding="utf-8") as file:
            expenses = json.load(file)

        if not isinstance(expenses, list):
            return []

        for item in expenses:
            if "date" not in item:
                item["date"] = date.today().isoformat()

        return expenses

    except (OSError, ValueError, TypeError, json.JSONDecodeError):
        return []


def calculate_budget_status(expenses, budget, month):
    """
    Calculate spending for a month.

    month format: YYYY-MM
    Returns: spent, remaining, percentage
    """
    budget = float(budget)

    if budget <= 0:
        raise ValueError("Budget must be greater than zero.")

    spent = sum(
        float(item.get("amount", 0))
        for item in expenses
        if str(item.get("date", "")).startswith(month)
    )

    remaining = budget - spent
    percentage = (spent / budget) * 100

    return spent, remaining, percentage


def main():
    expenses = load_expenses()
    budget = load_budget()
    current_month = date.today().strftime("%Y-%m")

    spent, remaining, percentage = calculate_budget_status(
        expenses, budget, current_month
    )

    print("Monthly Budget Manager")
    print("----------------------")
    print(f"Month: {current_month}")
    print(f"Budget: ₹{budget:.2f}")
    print(f"Spent: ₹{spent:.2f}")
    print(f"Remaining: ₹{remaining:.2f}")
    print(f"Budget used: {percentage:.1f}%")

    if remaining < 0:
        print("Warning: You have exceeded your budget!")
    else:
        print("Good! You are within your budget.")


if __name__ == "__main__":
    main()
