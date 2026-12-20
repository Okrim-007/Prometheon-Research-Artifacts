from datetime import datetime
from decimal import Decimal
from validation import validate_amount, validate_date, validate_category


def display_menu():
    """Display the main menu and return user choice."""
    print("\n" + "="*50)
    print("EXPENSE TRACKER")
    print("="*50)
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Summary")
    print("4. Exit")
    print("="*50)
    
    choice = input("Enter your choice (1-4): ").strip()
    return choice


def prompt_expense_details():
    """Prompt user for expense details with validation.
    
    Returns:
        tuple: (date, amount, category, description) or None if cancelled
    """
    print("\n--- Add New Expense ---")
    
    # Date
    while True:
        date_input = input("Date (YYYY-MM-DD, or press Enter for today): ").strip()
        if not date_input:
            date_input = datetime.now().strftime("%Y-%m-%d")
        try:
            date = validate_date(date_input)
            break
        except ValueError as e:
            print(f"Error: {e}")
    
    # Amount
    while True:
        amount_input = input("Amount: ").strip()
        try:
            amount = validate_amount(amount_input)
            break
        except ValueError as e:
            print(f"Error: {e}")
    
    # Category
    while True:
        category_input = input("Category: ").strip()
        try:
            category = validate_category(category_input)
            break
        except ValueError as e:
            print(f"Error: {e}")
    
    # Description (optional)
    description = input("Description (optional): ").strip()
    
    return date, amount, category, description


def display_expenses(expenses):
    """Display a list of expenses in formatted table.
    
    Args:
        expenses: List of expense tuples (id, date, amount, category, description)
    """
    print("\n" + "="*80)
    print("ALL EXPENSES")
    print("="*80)
    
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    print(f"{'ID':<5} {'Date':<12} {'Amount':>10} {'Category':<15} {'Description':<30}")
    print("-"*80)
    
    for exp_id, date, amount, category, description in expenses:
        amount_str = f"${amount:.2f}"
        desc_str = (description[:27] + "...") if len(description) > 30 else description
        print(f"{exp_id:<5} {date:<12} {amount_str:>10} {category:<15} {desc_str:<30}")
    
    print("="*80)


def display_summary(summary):
    """Display expense summary statistics.
    
    Args:
        summary: Dictionary with total, count, and categories
    """
    print("\n" + "="*50)
    print("EXPENSE SUMMARY")
    print("="*50)
    
    print(f"Total Expenses: {summary['count']}")
    print(f"Total Amount: ${summary['total']:.2f}")
    
    if summary['categories']:
        print("\nBy Category:")
        print("-"*50)
        print(f"{'Category':<20} {'Count':>8} {'Amount':>15}")
        print("-"*50)
        
        for category, count, amount in summary['categories']:
            print(f"{category:<20} {count:>8} ${amount:>14.2f}")
    
    print("="*50)
