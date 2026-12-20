from datetime import datetime
from models import Expense, validate_expense_data
import db


def add_expense_service(date: datetime, category: str, amount: float, description: str | None = None) -> int:
    validate_expense_data(date, category, amount, description)
    return db.add_expense(date, category, amount, description)


def get_summary_service(start_date: datetime | None = None, end_date: datetime | None = None) -> list[tuple[str, float]]:
    return db.get_expense_summaries(start_date, end_date)
