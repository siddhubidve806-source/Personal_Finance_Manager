import csv
import os
from expense import Expense

FILE_PATH = "data/expenses.csv"


def ensure_file():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(FILE_PATH):
        open(FILE_PATH, "w").close()


def load_expenses():
    ensure_file()
    expenses = []

    with open(FILE_PATH, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if row:
                expenses.append(Expense.from_list(row))

    return expenses


def save_expenses(expenses):
    ensure_file()

    with open(FILE_PATH, "w", newline="") as file:
        writer = csv.writer(file)
        for exp in expenses:
            writer.writerow(exp.to_list())
