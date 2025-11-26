from models import Expense
from manager import ExpenseManager
from utils import validate_amount , validate_date

def show_menu():
    print("====Expense Tracker====\n")
    print("1. Add Expense")
    print("2. List Expenses")
    print("3. Filter Expenses by Category")
    print("4. Exit")
    print("--------------------\n")


def main():
    manager = ExpenseManager()
    
    while True:
        show_menu()
        choice = input("Enter your choice : ")

        if choice == "1":
            try:
                amount = validate_amount(input("Enter amount: "))
                if not amount:
                    continue
                category = (input("Enter category: "))
                date = validate_date(input("Enter date (YYYY-MM-DD) [Leave blank for today]: ") or datetime.today().strftime("%Y-%m-%d"))
                description = input("Enter description (optional):")
                expense_id = len(manager.list_expenses()) + 1

                expense = Expense(id=expense_id, amount=amount, category=category, date=date, description=description)
                manager.add_expense(expense)
                print("Expense added successfully!!\n")

            except ValueError as e:
                print(f"Error: {e}")
        
        elif choice == "2":
            expenses = manager.list_expenses()
            if not expenses:
                print("No expenses recorded.")
            else:
                for exp in expenses:
                    print(f"ID: {exp.id}\n Amount: {exp.amount}\n Category: {exp.category}\n Date: {exp.date}\n Description: {exp.description}\n")

        elif choice == "3":
            cat = input("Enter category to filter by: ")
            filtered_expenses = manager.filter_by_category(cat)
            if not filtered_expenses:
                print(f"No expenses found in category '{cat}'.")
            else:
                for exp in filtered_expenses:
                    print(f"ID: {exp.id}\n Amount: {exp.amount}\n Category: {exp.category}\n Date: {exp.date}\n Description: {exp.description}\n")

        elif choice == "4":
            print("Exiting the program.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

