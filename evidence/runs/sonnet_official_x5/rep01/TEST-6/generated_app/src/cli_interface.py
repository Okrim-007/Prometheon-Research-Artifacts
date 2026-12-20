from decimal import Decimal


def show_menu():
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
    """Display a formatted list of all expenses."""
    if not expenses:
        print("\nNo expenses found.")
        return
    
    print("\n" + "="*80)
    print(f"{'ID':<6} {'Date':<12} {'Category':<20} {'Amount':<12} {'Description'}")
    print("="*80)
    
    for expense in expenses:
        expense_id = expense['id']
        date = expense['date']
        category = expense['category']
        amount = Decimal(expense['amount'])
        description = expense['description'] or ""
        
        print(f"{expense_id:<6} {date:<12} {category:<20} ${amount:>10.2f} {description}")
    
    print("="*80)
    print(f"Total expenses: {len(expenses)}")


def display_summary(summary, grand_total):
    """Display expense summary grouped by category."""
    if not summary:
        print("\nNo expenses found.")
        return
    
    print("\n" + "="*60)
    print("EXPENSE SUMMARY BY CATEGORY")
    print("="*60)
    print(f"{'Category':<30} {'Count':<10} {'Total'}")
    print("="*60)
    
    for row in summary:
        category = row['category']
        count = row['count']
        total = row['total']
        
        print(f"{category:<30} {count:<10} ${total:>10.2f}")
    
    print("="*60)
    print(f"{'GRAND TOTAL':<30} {'':<10} ${grand_total:>10.2f}")
    print("="*60)
