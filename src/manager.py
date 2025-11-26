import json
from pathlib import Path
from typing import List
from models import Expense

class ExpenseManager:
    def __init__(self, db_path: str=".data/expenses.json"):
        self.db_path = Path(db_path)
        self.expenses: List[Expense] = []
        self.load_expenses()

    def load_expenses(self):
        if not self.db_path.exists():
            self.db_path.parent.mkdir(parents=True, exist_ok=True)  # ensure directory exists
            self.db_path.write_text("[]")

        with open(self.db_path, "r") as f:
            expenses_data = json.load(f)
            self.expenses = [Expense(**item) for item in expenses_data]

    def save_expenses(self):
        with open(self.db_path, "w") as f:
            json.dump([expense.__dict__ for expense in self.expenses], f, indent=4)

    def add_expense(self, expense: Expense):
        self.expenses.append(expense)
        self.save_expenses()

    def list_expenses(self) -> List[Expense]:
        return self.expenses

    def filter_by_category(self, category: str) -> List[Expense]:
        return [expense for expense in self.expenses if expense.category == category]
