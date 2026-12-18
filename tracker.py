
# Project: Expense Tracker

# Installment: 6

# Author: Aris Clyde D. Solijon

# A personal expense tracker

def print_banner():
    """Display the expense tracker banner."""
    print("=" * 40)
    print(" EXPENSE TRACKER")
    print(" Know where your money goes.")
    print("=" * 40)


def print_menu():
    """Display the main menu."""
    print("MAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Display the goodbye message and author footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Aris Clyde D. Solijon | Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the correct message for an expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for an expense and add its record to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Display all expenses stored in the list."""
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        for index, expense in enumerate(expenses, start=1):
            print(
                f"  {index}. {expense['item']} "
                f"({expense['category']}):\t"
                f"${expense['amount']}"
            )


def show_total(expenses, tax_percent, budget):
    """Calculate and display the expense summary."""
    subtotal = 0
    count = len(expenses)

    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total
    over_budget = total > budget

    print("-" * 40)
    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal}")
    print(f"Tax ({tax_percent}%):\t${tax}")
    print(f"Grand total:\t${total}")

    if over_budget:
        print(f"Over budget by ${total - budget}!")
    elif total > budget * 0.90:
        print(f"Careful: only ${left} left.")
    else:
        print(f"Within budget. ${left} left.")

    print("-" * 40)


def main():
    """Run the expense tracker program."""
    print_banner()

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))

    print(f"Welcome, {name}!")

    expenses = []
    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print_footer(name)

        else:
            print("Please choose 1, 2, 3 or 4.")


main()
