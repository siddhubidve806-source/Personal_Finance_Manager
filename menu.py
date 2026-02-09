from expense import Expense
from utils import input_float, input_text
from reports import (
    total_expense,
    average_expense,
    category_report,
    generate_report_file,
)
from file_manager import load_expenses, save_expenses


def show_menu():
    print("\n--- Personal Finance Manager ---")
    print("1. Add Expense")
    print("2. Show Expenses")
    print("3. Reports Summary")
    print("4. Generate Report File")
    print("5. Exit")


def start_menu():
    expenses = load_expenses()

    while True:
        show_menu()
        choice = input("Choose option: ")

        if choice == "1":
            amount = input_float("Amount: ")
            category = input_text("Category: ")
            date = input_text("Date: ")
            desc = input("Description: ")

            expenses.append(Expense(amount, category, date, desc))
            save_expenses(expenses)
            print("Expense added.")

        elif choice == "2":
            if not expenses:
                print("No expenses found.")
            else:
                for e in expenses:
                    print(
                        f"{e.date} | {e.category} | {e.amount} | {e.description}"
                    )

        elif choice == "3":
            print("Total Expense:", total_expense(expenses))
            print("Average Expense:", average_expense(expenses))

            print("\nCategory Summary:")
            for cat, amt in category_report(expenses).items():
                print(cat, ":", amt)

        elif choice == "4":
            generate_report_file(expenses)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")
