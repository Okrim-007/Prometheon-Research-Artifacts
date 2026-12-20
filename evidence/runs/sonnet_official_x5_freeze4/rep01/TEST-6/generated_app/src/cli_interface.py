def show_menu():
    """Display the main menu and return user choice."""
    print("\n=== Expense Tracker ===")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Summary")
    print("4. Exit")
    choice = input("\nEnter your choice (1-4): ").strip()
    return choice

def prompt_expense_details():
    """Prompt user for expense details.
    
    Returns:
        dict: Dictionary with date, category, amount, description
    """
    print("\n--- Add New Expense ---")
    date = input("Date (YYYY-MM-DD): ").strip()
    category = input("Category: ").strip()
    amount = input("Amount: ").strip()
    description = input("Description (optional): ").strip()
    
    return {
        'date': date,
        'category': category,
        'amount': amount,
        'description': description
    }

def display_expenses(expenses):
    """Display a list of expenses in formatted table.
    
    Args:
        expenses: List of expense tuples (id, date, category, amount, description)
    """
    if not expenses:
        print("\nNo expenses found.")
        return
    
    print("\n--- All Expenses ---")
    print(f"{'ID':<5} {'Date':<12} {'Category':<15} {'Amount':>10} {'Description':<30}")
    print("-" * 75)
    
    for expense in expenses:
        exp_id, date, category, amount, description = expense
        print(f"{exp_id:<5} {date:<12} {category:<15} {amount:>10} {description:<30}")

def display_summary(summary):
    """Display expense summary statistics.
    
    Args:
        summary: Dictionary with total, count, and categories
    """
    print("\n--- Expense Summary ---")
    print(f"Total Expenses: {summary['count']}")
    print(f"Total Amount: ${summary['total']:.2f}")
    
    if summary['categories']:
        print("\nBy Category:")
        print(f"{'Category':<15} {'Amount':>12} {'Count':>8}")
        print("-" * 40)
        for category, amount, count in summary['categories']:
            print(f"{category:<15} ${amount:>11.2f} {count:>8}")
    else:
        print("\nNo expenses recorded yet.")
