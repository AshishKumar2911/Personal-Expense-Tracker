
import csv
from expense_manager import load_expenses

# Load saved expenses
expenses = load_expenses()

# Name of the exported file
FILE_NAME = "expenses_export.csv"

# Export expenses to CSV
try:
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["category", "amount", "date"]
        )

        # Write column headings
        writer.writeheader()

        # Write expense records
        for item in expenses:
            writer.writerow({
                "category": item["category"],
                "amount": item["amount"],
                "date": item["date"]
            })

    print("Expenses exported successfully!")
    print("File created:", FILE_NAME)
    print("Number of expenses:", len(expenses))

except (OSError, KeyError) as error:
    print("Export failed:", error)
