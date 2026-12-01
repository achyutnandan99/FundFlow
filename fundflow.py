
import csv
import math
import os
from datetime import datetime, date
import calendar

# ==============================
# FILE NAMES
# ==============================

EXPENSE_FILE = "expenses.csv"
BUDGET_FILE = "budget.txt"

# ==============================
# CATEGORIES
# ==============================

CATEGORIES = [
    "Food",
    "Travel",
    "Study",
    "Entertainment",
    "Rent",
    "Shopping",
    "Other"
]

# ==============================
# LOAD AND SAVE DATA
# ==============================

def load_expenses():
    expenses = []

    if not os.path.exists(EXPENSE_FILE):
        return expenses

    try:
        with open(EXPENSE_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                expenses.append({
                    "id": int(row["id"]),
                    "amount": float(row["amount"]),
                    "category": row["category"],
                    "date": row["date"],
                    "note": row["note"]
                })

    except (ValueError, KeyError, csv.Error, OSError):
        print("Error reading expense file.")

    return expenses

def save_expenses(expenses):
    try:
        with open(EXPENSE_FILE, "w", newline="", encoding="utf-8") as file:
            fieldnames = ["id", "amount", "category", "date", "note"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(expenses)

    except OSError:
        print("Error saving expenses.")

def load_budget():
    if not os.path.exists(BUDGET_FILE):
        return 0.0

    try:
        with open(BUDGET_FILE, "r", encoding="utf-8") as file:
            budget = float(file.read())

            if budget < 0:
                return 0.0

            return budget

    except (ValueError, OSError):
        return 0.0

def save_budget(budget):
    try:
        with open(BUDGET_FILE, "w", encoding="utf-8") as file:
            file.write(str(budget))

    except OSError:
        print("Error saving budget.")

# ==============================
# INPUT VALIDATION
# ==============================

def get_amount():
    while True:
        try:
            amount = float(input("Enter amount (₹): "))

            # float() also accepts "nan" and "inf"; one such entry would
            # turn every total and alert into nan/inf.
            if not math.isfinite(amount):
                print("Invalid amount. Please enter a number.")
            elif amount <= 0:
                print("Amount must be greater than 0.")
            else:
                return amount

        except ValueError:
            print("Invalid amount. Please enter a number.")

def get_date():
    while True:
        date_input = input(
            "Enter date (YYYY-MM-DD) or press Enter for today: "
        ).strip()

        if date_input == "":
            return date.today().isoformat()

        try:
            entered_date = datetime.strptime(date_input, "%Y-%m-%d")
            return entered_date.strftime("%Y-%m-%d")

        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")

def get_category():
    print("\nCategories:")

    for i, category in enumerate(CATEGORIES, start=1):
        print(f"{i}. {category}")

    while True:
        try:
            choice = int(input("Choose category: "))

            if 1 <= choice <= len(CATEGORIES):
                return CATEGORIES[choice - 1]

            print("Please choose a valid category.")

        except ValueError:
            print("Please enter a number.")

# ==============================
# ADD EXPENSE
# ==============================

def add_expense(expenses):
    print("\n========== ADD EXPENSE ==========")

    amount = get_amount()
    category = get_category()
    expense_date = get_date()
    note = input("Enter note: ").strip()

    if expenses:
        new_id = max(expense["id"] for expense in expenses) + 1
    else:
        new_id = 1

    new_expense = {
        "id": new_id,
        "amount": amount,
        "category": category,
        "date": expense_date,
        "note": note
    }

    expenses.append(new_expense)
    save_expenses(expenses)

    print("\nExpense saved successfully!")
    print(f"Expense ID: {new_id}")
    print(f"Amount: ₹{amount:.2f}")
    print(f"Category: {category}")

# ==============================
# VIEW EXPENSES
# ==============================

def view_expenses(expenses):
    print("\n========== ALL EXPENSES ==========")

    if not expenses:
        print("No expenses found.")
        return

    print(
        f"{'ID':<5}"
        f"{'Amount':<13}"
        f"{'Category':<18}"
        f"{'Date':<15}"
        f"Note"
    )
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['id']:<5}"
            f"₹{expense['amount']:<12.2f}"
            f"{expense['category']:<18}"
            f"{expense['date']:<15}"
            f"{expense['note']}"
        )

# ==============================
# FIND EXPENSE
# ==============================

def find_expense(expenses, expense_id):
    for expense in expenses:
        if expense["id"] == expense_id:
            return expense

    return None

# ==============================
# EDIT EXPENSE
# ==============================

def edit_expense(expenses):
    print("\n========== EDIT EXPENSE ==========")

    if not expenses:
        print("No expenses available.")
        return

    view_expenses(expenses)

    try:
        expense_id = int(input("\nEnter Expense ID to edit: "))
    except ValueError:
        print("Invalid ID.")
        return

    expense = find_expense(expenses, expense_id)

    if expense is None:
        print("Expense not found.")
        return

    print("\nEnter new details.")

    expense["amount"] = get_amount()
    expense["category"] = get_category()
    expense["date"] = get_date()
    expense["note"] = input("Enter new note: ").strip()

    save_expenses(expenses)
    print("\nExpense updated successfully!")

# ==============================
# DELETE ONE EXPENSE
# ==============================

def delete_expense(expenses):
    print("\n========== DELETE EXPENSE ==========")

    if not expenses:
        print("No expenses available.")
        return

    view_expenses(expenses)

    try:
        expense_id = int(input("\nEnter Expense ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return

    expense = find_expense(expenses, expense_id)

    if expense is None:
        print("Expense not found.")
        return

    print(
        f"\nYou are deleting ₹{expense['amount']:.2f} "
        f"spent on {expense['category']}."
    )

    confirmation = input("Are you sure? (y/n): ").strip().lower()

    if confirmation == "y":
        expenses.remove(expense)
        save_expenses(expenses)
        print("Expense deleted successfully.")
    else:
        print("Delete cancelled.")

# ==============================
# SET MONTHLY BUDGET
# ==============================

def set_budget():
    print("\n========== SET MONTHLY BUDGET ==========")

    while True:
        try:
            budget = float(input("Enter monthly budget (₹): "))

            if not math.isfinite(budget):
                print("Please enter a valid number.")
                continue

            if budget <= 0:
                print("Budget must be greater than 0.")
                continue

            save_budget(budget)
            print(f"\nMonthly budget set to ₹{budget:.2f}")
            return budget

        except ValueError:
            print("Please enter a valid number.")

# ==============================
# RESET ALL DATA
# ==============================

def reset_data(expenses):
    print("\n========== RESET ALL DATA ==========")
    print("WARNING: This will permanently clear:")
    print("1. All saved expense records")
    print("2. Your monthly budget")

    confirmation = input(
        "\nType RESET to confirm: "
    ).strip()

    if confirmation == "RESET":
        # Clear the existing list and save an empty CSV.
        expenses.clear()
        save_expenses(expenses)

        # Reset the saved budget.
        save_budget(0.0)

        print("\nAll expense data has been reset.")
        print("Monthly budget is now ₹0.00.")
        print("You can start entering new expenses.")

    else:
        print("\nReset cancelled. Your data is unchanged.")

# ==============================
# CURRENT MONTH EXPENSES
# ==============================

def get_current_month_expenses(expenses):
    current_month = date.today().strftime("%Y-%m")

    return [
        expense for expense in expenses
        if expense["date"].startswith(current_month)
    ]

# ==============================
# CALCULATE TOTAL SPENDING
# ==============================

def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total

# ==============================
# CATEGORY-WISE TOTALS
# ==============================

def calculate_category_totals(expenses):
    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category not in category_totals:
            category_totals[category] = 0

        category_totals[category] += amount

    return category_totals

# ==============================
# BUDGET ALERTS
# ==============================

def budget_alert(total_spent, budget):
    if budget <= 0:
        print("\nNo monthly budget has been set.")
        return

    percentage = (total_spent / budget) * 100

    print(f"\nBudget used: {percentage:.2f}%")

    if total_spent >= budget:
        print(
            "ALERT: You have reached or exceeded "
            "your monthly budget!"
        )

    elif total_spent >= budget * 0.80:
        print(
            "WARNING: You have used 80% or more "
            "of your monthly budget."
        )

    else:
        print("You are within your budget.")

# ==============================
# DAILY SAFE-TO-SPEND
# ==============================

def calculate_safe_to_spend(budget, total_spent):
    today = date.today()

    days_in_month = calendar.monthrange(
        today.year, today.month
    )[1]

    days_left = days_in_month - today.day + 1
    remaining = budget - total_spent

    if days_left <= 0:
        return 0

    return remaining / days_left

# ==============================
# VIEW SUMMARY
# ==============================

def show_summary(expenses, budget):
    print("\n========== FUND FLOW SUMMARY ==========")

    monthly_expenses = get_current_month_expenses(expenses)
    total_spent = calculate_total(monthly_expenses)
    remaining = budget - total_spent

    print(f"\nMonthly Budget : ₹{budget:.2f}")
    print(f"Total Spent    : ₹{total_spent:.2f}")
    print(f"Remaining      : ₹{remaining:.2f}")

    budget_alert(total_spent, budget)

    print("\n---------- CATEGORY SPENDING ----------")

    category_totals = calculate_category_totals(monthly_expenses)

    if not category_totals:
        print("No expenses this month.")

    else:
        sorted_categories = sorted(
            category_totals.items(),
            key=lambda item: item[1],
            reverse=True
        )

        for category, amount in sorted_categories:
            print(f"{category:<18} ₹{amount:.2f}")

        top_category = sorted_categories[0]

        print(
            f"\nTop spending category: {top_category[0]} "
            f"(₹{top_category[1]:.2f})"
        )

    print("\n---------- DAILY SAFE-TO-SPEND ----------")

    if budget > 0:
        safe_amount = calculate_safe_to_spend(
            budget, total_spent
        )

        if safe_amount < 0:
            print(
                "Budget exceeded. Avoid additional spending."
            )
        else:
            print(
                f"Recommended daily spending: ₹{safe_amount:.2f}"
            )
    else:
        print(
            "Set a monthly budget to calculate "
            "daily safe-to-spend."
        )

# ==============================
# MAIN MENU
# ==============================

def show_menu():
    print("\n")
    print("=" * 45)
    print("             FUND FLOW")
    print("     Smart Expense Management System")
    print("=" * 45)

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Edit Expense")
    print("4. Delete Expense")
    print("5. Set Monthly Budget")
    print("6. View Summary")
    print("7. Exit")
    print("8. Reset All Data")

    print("=" * 45)

# ==============================
# MAIN PROGRAM
# ==============================

def main():
    expenses = load_expenses()
    budget = load_budget()

    print("\nWelcome to FundFlow!")
    print("Your Smart Expense Management System.")

    while True:
        show_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            edit_expense(expenses)

        elif choice == "4":
            delete_expense(expenses)

        elif choice == "5":
            budget = set_budget()

        elif choice == "6":
            show_summary(expenses, budget)

        elif choice == "7":
            print("\nThank you for using FundFlow!")
            print("Goodbye!")
            break

        elif choice == "8":
            reset_data(expenses)
            budget = load_budget()

        else:
            print("\nInvalid choice. Please select 1-8.")

# ==============================
# START PROGRAM
# ==============================

if __name__ == "__main__":
    main()