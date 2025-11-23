import json
import os

FILE = "expenses.json"

# Load existing expenses
def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

# Save expenses to file
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# Add a new expense
def add_expense():
    date = input("Enter date (DD/MM/YYYY): ")
    category = input("Enter category (Food, Travel, Shopping,Bills etc.): ")
    amount = float(input("Enter amount: "))

    expense = {
        "date": date,
        "category": category,
        "amount": amount
    }

    data = load_data()
    data.append(expense)
    save_data(data)

    print("\nExpense added successfully!\n")

# View all expenses
def view_expenses():
    data = load_data()
    if not data:
        print("\nNo expenses recorded yet.\n")
        return

    print("\n----- All Expenses -----")
    for e in data:
        print(f"{e['date']} | {e['category']} | ₹{e['amount']}")
    print()

# View total amount spent
def total_expenses():
    data = load_data()
    total = sum(e["amount"] for e in data)
    print(f"\nTotal money spent: ₹{total}\n")

# Main menu
def main():
    while True:
        print("====== Expense Tracker ======")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Spent")
        print("4. Exit")

        choice = int(input("Choose an option (1/2/3/4): "))

        if choice == 1:
            add_expense()
        elif choice == 2:
            view_expenses()
        elif choice == 3:
            total_expenses()
        elif choice == 4:
            print("Exiting!")
            break
        else:
            print("\nInvalid choice! Try again.\n")

main()