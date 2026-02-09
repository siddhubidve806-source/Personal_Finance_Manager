import os
from datetime import datetime


def total_expense(expenses):
    return sum(e.amount for e in expenses)


def average_expense(expenses):
    if not expenses:
        return 0
    return total_expense(expenses) / len(expenses)


def category_report(expenses):
    data = {}
    for e in expenses:
        data[e.category] = data.get(e.category, 0) + e.amount
    return data


def generate_report_file(expenses):
    os.makedirs("reports", exist_ok=True)

    filename = f"reports/report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

    with open(filename, "w") as file:
        file.write("Expense Report\n")
        file.write("====================\n")

        file.write(f"Total Expense: {total_expense(expenses)}\n")
        file.write(f"Average Expense: {average_expense(expenses)}\n\n")

        file.write("Category-wise Expenses:\n")
        for cat, amt in category_report(expenses).items():
            file.write(f"{cat}: {amt}\n")

    print("Report saved:", filename)
