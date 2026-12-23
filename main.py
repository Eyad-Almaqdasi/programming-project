"""Track personal expenses in Omani rials during one session."""

from decimal import Decimal, InvalidOperation

expenses = []


def read_text(prompt):
    """Ask for text until the user enters a non-empty value."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Please enter some text.")


def read_amount():
    """Read a positive amount in rials with up to three decimal places."""
    while True:
        text = input("Enter expense amount: ").strip()
        try:
            amount = Decimal(text)
            if amount.is_finite() and 0 < amount < 10**12:
                if amount == amount.quantize(Decimal("0.001")):
                    return amount
        except InvalidOperation:
            pass
        print("Enter a positive amount below 1 trillion, e.g. 2.500.")


def add_expense():
    """Collect one expense and append its dictionary to the list."""
    description = read_text("Enter expense description: ")
    amount = read_amount()
    category = read_text("Enter expense category: ").lower()

    expense = {
        "description": description,
        "amount": amount,
        "category": category,
    }
    expenses.append(expense)
    print("Expense added successfully!")


def show_expenses(records):
    """Display a numbered list of matching expenses."""
    if not records:
        print("No expenses found.")
        return
    for number, item in enumerate(records, start=1):
        print(f"{number}. {item['description']} | {item['category']} | "
              f"{item['amount']:.3f} OMR")


def search_expenses():
    """Find descriptions containing the search text in any letter case."""
    keyword = read_text("Search description: ").lower()
    matches = []
    for item in expenses:
        if keyword in item["description"].lower():
            matches.append(item)
    show_expenses(matches)


def show_category():
    """List unique categories and show expenses in the selected one."""
    categories = {item["category"] for item in expenses}
    if not categories:
        print("No expenses found.")
        return
    print("Categories:", ", ".join(sorted(categories)))
    category = read_text("Choose a category: ").lower()
    category_expenses = [
        item for item in expenses if item["category"] == category
    ]
    show_expenses(category_expenses)


def expense_summary():
    """Return a tuple containing total spending and the largest amount."""
    amounts = [item["amount"] for item in expenses]
    total = sum(amounts, Decimal("0"))
    highest = max(amounts, default=Decimal("0"))
    return total, highest


def show_summary():
    """Print the two amounts returned by expense_summary."""
    total, highest = expense_summary()
    print(f"Total: {total:.3f} OMR")
    print(f"Highest expense: {highest:.3f} OMR")


def select_index():
    """Return a valid list index or None if selection is cancelled."""
    show_expenses(expenses)
    if not expenses:
        return None
    while True:
        try:
            number = int(input("Expense number (0 to cancel): "))
            if number == 0:
                return None
            if 1 <= number <= len(expenses):
                return number - 1  # List indexes start at zero.
        except ValueError:
            pass
        print("Choose a number from the list.")


def update_expense():
    """Replace one field of a selected expense."""
    index = select_index()
    if index is None:
        return
    item = expenses[index]
    field = input("Change 1. Description  2. Amount  3. Category: ").strip()
    if field == "1":
        item["description"] = read_text("New description: ")
    elif field == "2":
        item["amount"] = read_amount()
    elif field == "3":
        item["category"] = read_text("New category: ").lower()
    else:
        print("No changes made.")
        return
    print("Expense updated.")


def delete_expense():
    """Remove the chosen record only after confirmation."""
    index = select_index()
    if index is None:
        return
    if input("Delete this expense? (y/n): ").strip().lower() == "y":
        expenses.pop(index)
        print("Expense deleted.")
    else:
        print("Deletion cancelled.")


def main():
    """Run the menu until the user chooses to exit."""
    while True:
        print("\nPersonal Expense Tracker")
        print("1. Add expense      2. View all")
        print("3. Search           4. Filter by category")
        print("5. Update           6. Delete")
        print("7. Summary          8. Last three expenses")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            search_expenses()
        elif choice == "4":
            show_category()
        elif choice == "5":
            update_expense()
        elif choice == "6":
            delete_expense()
        elif choice == "7":
            show_summary()
        elif choice == "8":
            show_expenses(expenses[-3:])  # Keep the original list intact.
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Choose an option from 0 to 8.")


if __name__ == "__main__":
    main()
