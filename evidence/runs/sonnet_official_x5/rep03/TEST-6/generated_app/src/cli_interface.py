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
    """Prompt user for expense details and return as dictionary."""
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
    """Display a list of expenses in formatted table."""
    if not expenses:
        print("\nNo expenses found.")
        return
    
    print("\n--- All Expenses ---")
    print(f"{'ID':<5} {'Date':<12} {'Category':<20} {'Amount':<12} {'Description':<30}")
    print("-" * 85)
    
    for expense in expenses:
        expense_id = expense['id']
        date = expense['date']
        category = expense['category']
        amount = f"${expense['amount']}"
        description = expense['description'][:27] + '...' if len(expense['description']) > 30 else expense['description']
        
        print(f"{expense_id:<5} {date:<12} {category:<20} {amount:<12} {description:<30}")
    
    print(f"\nTotal expenses: {len(expenses)}")


def display_summary(summary, grand_total):
    """Display expense summary by category."""
    if not summary:
        print("\nNo expenses to summarize.")
        return
    
    print("\n--- Expense Summary ---")
    print(f"{'Category':<20} {'Count':<10} {'Total':<15}")
    print("-" * 45)
    
    for row in summary:
        category = row['category']
        count = row['count']
        total = f"${row['total']:.2f}"
        print(f"{category:<20} {count:<10} {total:<15}")
    
    print("-" * 45)
    print(f"{'GRAND TOTAL':<20} {'':<10} ${grand_total:.2f}")
