from typing import List, Dict
from collections import defaultdict
from src.models import Expense


def generate_summary(expenses: List[Expense]) -> Dict[str, Dict[str, float]]:
    """
    Generate a summary of expenses grouped by category and date.
    Returns a dict with keys as categories, values as dicts mapping date strings to total amounts.
    """
    summary = defaultdict(lambda: defaultdict(float))
    for exp in expenses:
        date_str = exp.date.isoformat()
        summary[exp.category][date_str] += exp.amount
    # Convert defaultdicts to normal dicts
    return {cat: dict(date_map) for cat, date_map in summary.items()}
