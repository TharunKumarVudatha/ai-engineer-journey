import json
import os

EXPENSES_FILE = "expenses.json"

def load_expenses():
    if not os.path.exists(EXPENSES_FILE):
        return []
    try:
        with open(EXPENSES_FILE, "r") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        print(f"Warning: {EXPENSES_FILE} is broken. Starting fresh.")
        return []
    if not isinstance(data, list):
        return []
    return data

def save_expenses(expenses):
    try:
        with open(EXPENSES_FILE, "w") as f:
            json.dump(expenses, f, indent=2)
    except OSError as error:
        print("Could not save:", error)

def ask_amount():
    while True:
        answer = input("Amount: ").strip()
        try:
            amount = float(answer)
        except ValueError:
            print("Please type a number, like 12.50")
            continue
        if amount <= 0:
            print("Amount must be more than 0.")
            continue
        return amount

def ask_text(prompt):
    while True:
        answer = input(prompt).strip()
        if answer != "":
            return answer
        print("This can't be empty.")

def add_expense(expenses):
    amount = ask_amount()
    category = ask_text("Category (e.g food, travel, bills): ").lower()
    description = ask_text("Description: ")

    expense = {
        "amount": amount,
        "category": category,
        "description": description
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"Added {amount:.2f} to '{category}'.")

def list_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    print()
    print(f"{'#':<4}{'Amount':>10} {'Category':<12}Description")
    print("-"*45)
    for number, e in enumerate(expenses, start=1):
        print(f"{number:<4}{e['amount']:>10.2f} {e['category']:<12}{e['description']}")

def totals_by_category(expenses):
    totals = {}
    for e in expenses:
        category = e["category"]
        totals[category] = totals.get(category, 0) + e["amount"]
    return totals

def show_totals(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    totals = totals_by_category(expenses)
    grand_total = 0

    print()
    print(f"{'Category':<12}{'Total':>10}")
    print("-" * 22)
    for category, amount in totals.items():
        print(f"{category:<12}{amount:>10.2f}")
        grand_total += amount
    print("-" * 22)
    print(f"{'ALL':<12}{grand_total:>10.2f}")

def biggest_expense(expenses):
    if len(expenses) == 0:
        return None
    highest = expenses[0]
    for e in expenses:
        if e["amount"] > highest["amount"]:
            highest = e
    return highest

def show_biggest(expenses):
    big = biggest_expense(expenses)
    if big is None:
        print("No expense yet.")
        return
    print(f"Biggest: {big['amount']:.2f} on {big['category']}")

def cheapest(expenses):
    if len(expenses) == 0:
        return None
    lowest = expenses[0]
    for e in expenses:
        if e["amount"] < lowest["amount"]:
            lowest = e
    return lowest

def show_lowest(expneses):
    small = cheapest(expneses)
    if small is None:
        print("No expense yet.")
        return
    print(f"Cheapest: {small['amount']:.2f} on {small['category']}")

def main():
    expenses = load_expenses()
    print("===Expense Tracker===")
    print(f"Loaded {len(expenses)} expense(s).")

    while True:
        print()
        print("1) Add expense 2) List expense 3) Totals by Category 4) Quit 5)Biggest expense 6)Cheapest expense")
        choice = input("Choose: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            show_totals(expenses)
        elif choice == "4":
            print("Saved. Bye!")
            break
        elif choice == "5":
            show_biggest(expenses)
        elif choice == "6":
            show_lowest(expenses)
        else:
            print("Please type 1, 2, 3, 4, 5 or 6")

if __name__ == "__main__":
    main()