import json
import os
from datetime import datetime

class Expense:
    def __init__(self, amount, category, date=None):
        self.amount = amount
        self.category = category
        self.date = date if date else datetime.now().strftime("%Y-%m-%d")

    def to_dict(self):
        return {"amount": self.amount, "category": self.category, "date": self.date}


class ExpenseTracker:
    def __init__(self, filename="expenses.json"):
        self.filename = filename
        self.expenses = []
        self.load_data()

    def add_expense(self, amount, category):
        expense = Expense(amount, category)
        self.expenses.append(expense)
        self.save_data()
        print(f"✅ Added {amount} to {category} on {expense.date}")

    def view_expenses(self):
        if not self.expenses:
            print("📭 No expenses recorded yet.")
            return
        print("\n📋 All Expenses:")
        for i, exp in enumerate(self.expenses, 1):
            print(f"{i}. {exp.date} - {exp.category} - ${exp.amount}")

    def summary_by_category(self):
        summary = {}
        for exp in self.expenses:
            summary[exp.category] = summary.get(exp.category, 0) + exp.amount
        print("\n📊 Expense Summary by Category:")
        for cat, total in summary.items():
            print(f"{cat}: ${total}")

    def save_data(self):
        data = [exp.to_dict() for exp in self.expenses]
        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                data = json.load(file)
                self.expenses = [Expense(**item) for item in data]


def main():
    tracker = ExpenseTracker()

    while True:
        print("\n=== PERSONAL EXPENSE TRACKER ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Summary by Category")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            amount = float(input("Enter amount: $"))
            category = input("Enter category (Food, Transport, etc.): ")
            tracker.add_expense(amount, category)
        elif choice == "2":
            tracker.view_expenses()
        elif choice == "3":
            tracker.summary_by_category()
        elif choice == "4":
            print("👋 Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("❌ Invalid choice! Try again.")


if __name__ == "__main__":
    main()
