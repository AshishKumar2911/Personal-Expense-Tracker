
import matplotlib.pyplot as plt

from expense_manager import (
    load_expenses,
    calculate_total,
    calculate_category_totals,
    calculate_monthly_totals
)


# Load saved expenses
expenses = load_expenses()

if not expenses:
    print("No expenses found. Add some expenses first.")

else:
    # Calculate totals using reusable functions
    total = calculate_total(expenses)
    category_totals = calculate_category_totals(expenses)
    monthly_totals = calculate_monthly_totals(expenses)

    print("Total spending: Rs.", total)
    print("Category totals:", category_totals)
    print("Monthly totals:", monthly_totals)

    # Category pie chart
    if category_totals:
        plt.figure()
        plt.pie(
            list(category_totals.values()),
            labels=list(category_totals.keys()),
            autopct="%1.1f%%"
        )
        plt.title("Spending by Category")
        plt.tight_layout()
        plt.show()

    # Monthly bar chart
    if monthly_totals:
        months = sorted(monthly_totals.keys())
        amounts = [monthly_totals[month] for month in months]

        plt.figure()
        plt.bar(months, amounts)
        plt.title("Monthly Spending Report")
        plt.xlabel("Month")
        plt.ylabel("Amount (Rs.)")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
