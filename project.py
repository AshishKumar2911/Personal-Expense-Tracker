
import json

FILE_NAME = "expenses.json"


def load_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


def get_amount():
    while True:
        try:
            amount = int(input("Enter amount in rupees: "))

            if amount < 0:
                print("Amount cannot be negative!")
                continue

            return amount

        except ValueError:
            print("Please enter a whole number.")


def add_expense(expenses):
    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    amount = get_amount()

    expense = {
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense saved successfully!")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    for i, expense in enumerate(expenses):
        print(
            i, "-", expense["category"],
            ": Rs.", expense["amount"]
        )


def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("Total spending: Rs.", total)


def search_category(expenses):
    search = input("Enter category to search: ").strip().lower()
    found = False
    total = 0

    for expense in expenses:
        if expense["category"].lower() == search:
            print(expense["category"], ": Rs.", expense["amount"])
            total += expense["amount"]
            found = True

    if found:
        print("Category total: Rs.", total)
    else:
        print("No matching expenses found.")


def edit_expense(expenses):
    view_expenses(expenses)

    if not expenses:
        return

    try:
        index = int(input("Enter expense index to edit: "))

        if not 0 <= index < len(expenses):
            print("Invalid index!")
            return

        expenses[index]["amount"] = get_amount()
        save_expenses(expenses)
        print("Expense updated!")

    except ValueError:
        print("Please enter a valid index.")


def delete_expense(expenses):
    view_expenses(expenses)

    if not expenses:
        return

    try:
        index = int(input("Enter expense index to delete: "))

        if not 0 <= index < len(expenses):
            print("Invalid index!")
            return

        removed = expenses.pop(index)
        save_expenses(expenses)
        print("Deleted:", removed["category"])

    except ValueError:
        print("Please enter a valid index.")


def main():
    expenses = load_expenses()

    while True:
        print("\n--- PERSONAL EXPENSE TRACKER ---")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Calculate total")
        print("4. Search category")
        print("5. Edit expense")
        print("6. Delete expense")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            calculate_total(expenses)
        elif choice == "4":
            search_category(expenses)
        elif choice == "5":
            edit_expense(expenses)
        elif choice == "6":
            delete_expense(expenses)
        elif choice == "7":
            print("Thank you for using the tracker!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
