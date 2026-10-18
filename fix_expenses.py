
import json
from datetime import date

# Read the existing expense file
with open("expenses.json", "r") as file:
    expenses = json.load(file)

# Add today's date to older records
for item in expenses:
    if "date" not in item:
        item["date"] = date.today().isoformat()

# Save the updated records
with open("expenses.json", "w") as file:
    json.dump(expenses, file, indent=4)

print("Success! Dates added to your expenses.")
