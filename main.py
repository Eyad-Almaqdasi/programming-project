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
