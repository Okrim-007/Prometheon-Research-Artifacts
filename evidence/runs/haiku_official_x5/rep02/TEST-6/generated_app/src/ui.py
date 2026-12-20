import sys
from decimal import Decimal
from typing import List, Optional, Dict, Any
from src.models import Expense, Category, Summary

def format_currency(amount: Decimal) -> str:
    """Format amount as currency string."""
    return f"${amount:.2f}"

def display_table(headers: List[str], rows: List[List[Any]]) -> None:
    """Display data as formatted table."""
    if not rows:
        print("No data to display.")
        return
    
    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(cell)))
    
    header_line = " | ".join(h.ljust(col_widths[i]) for i, h in enumerate(headers))
    print(header_line)
    print("-" * len(header_line))
    
    for row in rows:
        print(" | ".join(str(cell).ljust(col_widths[i]) for i, cell in enumerate(row)))

def display_summary(summary: Summary, categories: Dict[int, str]) -> None:
    """Display expense summary."""
    print(f"\nTotal Expenses: {format_currency(summary.total)}")
    print(f"Number of Expenses: {summary.count}")
    
    if summary.by_category:
        print("\nBy Category:")
        for cat_id, data in summary.by_category.items():
            cat_name = categories.get(cat_id, f"Category {cat_id}")
            print(f"  {cat_name}: {format_currency(data['total'])} ({data['count']} expenses)")

def prompt_expense_input() -> Dict[str, Any]:
    """Prompt user for expense input."""
    print("\n--- Record Expense ---")
    try:
        category_id = int(input("Category ID: "))
        amount = Decimal(input("Amount: "))
        date = input("Date (YYYY-MM-DD): ")
        description = input("Description (optional): ").strip() or None
        return {'category_id': category_id, 'amount': amount, 'date': date, 'description': description}
    except ValueError as e:
        print(f"Invalid input: {e}")
        return None

def prompt_filter_options() -> Dict[str, Any]:
    """Prompt user for filter options."""
    print("\n--- Filter Options ---")
    start_date = input("Start date (YYYY-MM-DD, optional): ").strip() or None
    end_date = input("End date (YYYY-MM-DD, optional): ").strip() or None
    category_id = input("Category ID (optional): ").strip()
    category_id = int(category_id) if category_id else None
    return {'start_date': start_date, 'end_date': end_date, 'category_id': category_id}

def display_categories(categories: List[Category]) -> None:
    """Display list of categories."""
    if not categories:
        print("No categories found.")
        return
    headers = ["ID", "Name", "Description"]
    rows = [[c.id, c.name, c.description or ""] for c in categories]
    display_table(headers, rows)

def display_expenses(expenses: List[Expense]) -> None:
    """Display list of expenses."""
    if not expenses:
        print("No expenses found.")
        return
    headers = ["ID", "Category ID", "Amount", "Date", "Description"]
    rows = [[e.id, e.category_id, format_currency(e.amount), e.date, e.description or ""] for e in expenses]
    display_table(headers, rows)
