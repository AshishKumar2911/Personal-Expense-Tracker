
import json
import os

CATEGORY_BUDGET_FILE = "category_budgets.json"


def load_category_budgets():
    if not os.path.exists(CATEGORY_BUDGET_FILE):
        return {}

    try:
        with open(CATEGORY_BUDGET_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, dict):
            return data

        return {}

    except (OSError, ValueError, TypeError):
        return {}


def save_category_budgets(budgets):
    with open(CATEGORY_BUDGET_FILE, "w", encoding="utf-8") as file:
        json.dump(budgets, file, indent=4)


def calculate_category_spending(expenses, month):
    totals = {}

    for item in expenses:
        expense_date = str(item.get("date", ""))

        if expense_date.startswith(month):
            category = item.get("category", "Other")
            amount = float(item.get("amount", 0))

            totals[category] = totals.get(category, 0) + amount

    return totals


def get_category_budget_status(expenses, budgets, month):
    spending = calculate_category_spending(expenses, month)
    results = {}

    for category, budget in budgets.items():
        budget = float(budget)
        spent = spending.get(category, 0)

        results[category] = {
            "budget": budget,
            "spent": spent,
            "remaining": budget - spent,
            "exceeded": spent > budget
        }

    return results


if __name__ == "__main__":
    print("Category Budget Manager")
    print("-----------------------")

    budgets = load_category_budgets()
    print("Saved category budgets:", budgets)
