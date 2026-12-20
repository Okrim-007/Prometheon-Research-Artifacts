from datetime import datetime
from decimal import Decimal

def display_menu():
    """Display the main menu."""
    print("\n" + "="*50)
    print("EXPENSE TRACKER")
    print("="*50)
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Summary")
    print("4. Exit")
    print("="*50)

def prompt_expense_details():
    """Prompt user for expense details.
    
    Returns:
        dict: Dictionary with date, amount, category, description or None if cancelled
    """
    print("\nEnter Expense Details:")
    print("(Press Ctrl+C to cancel)\n")
    
    try:
        date = input("Date (YYYY-MM-DD) [today]: ").strip()
        if not date:
            date = datetime.now().strftime('%Y-%m-%d')
        
        amount = input("Amount: ").strip()
        category = input("Category: ").strip()
        description = input("Description: ").strip()
        
        return {
            'date': date,
            'amount': amount,
            'category': category,
            'description': description
        }
    except KeyboardInterrupt:
        print("\n\nCancelled.")
        return None

def display_expenses(expenses):
    """Display a list of expenses.
    
    Args:
        expenses: List of tuples (id, date, amount, category, description)
    """
    if not expenses:
        print("\nNo expenses found.")
        return
    
    print("\n" + "="*80)
    print(f"{'ID':<6} {'Date':<12} {'Amount':>10} {'Category':<15} {'Description'}")
    print("="*80)
    
    for expense in expenses:
        exp_id, date, amount, category, description = expense
        print(f"{exp_id:<6} {date:<12} ${amount:>9.2f} {category:<15} {description}")
    
    print("="*80)
    print(f"Total expenses: {len(expenses)}")

def display_summary(summary):
    """Display expense summary.
    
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
        for category, amount, count in summary['categories']:
            print(f"{category:<20} ${amount:>10.2f} ({count} expenses)")
    
    print("="*50)
