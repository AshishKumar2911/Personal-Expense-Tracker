
import json
import os
from datetime import date, datetime

FILE_NAME = "expenses.json"


# Read expenses from the JSON file
def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:
        expenses = json.load(file)

    # Add dates to records from older versions
    for item in expenses:
        if "date" not in item:
            item["date"] = date.today().isoformat()

        # Check that each date is valid
        datetime.strptime(item["date"], "%Y-%m-%d")

    return expenses


# Save expenses to the JSON file
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# Calculate total spending
def calculate_total(expenses):
    total = 0

    for item in expenses:
        total += item["amount"]

    return total


# Calculate spending by category
def calculate_category_totals(expenses):
    totals = {}

    for item in expenses:
        category = item["category"]
        amount = item["amount"]

        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount

    return totals


# Calculate spending by month
def calculate_monthly_totals(expenses):
    totals = {}

    for item in expenses:
        month = item["date"][:7]
        totals[month] = totals.get(month, 0) + item["amount"]

    return totals
