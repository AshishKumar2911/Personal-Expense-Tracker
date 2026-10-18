
from expense_manager import (
    load_expenses,
    calculate_total,
    calculate_category_totals,
    calculate_monthly_totals
)

expenses = load_expenses()

print("Total spending:", calculate_total(expenses))
print("Category totals:", calculate_category_totals(expenses))
print("Monthly totals:", calculate_monthly_totals(expenses))
