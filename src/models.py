from dataclasses import dataclass
from datetime import datetime

@dataclass
class Expense:
    id: int
    amount: float
    category: str
    date: str = datetime.today().strftime("%Y-%m-%d")
    description: str = ""