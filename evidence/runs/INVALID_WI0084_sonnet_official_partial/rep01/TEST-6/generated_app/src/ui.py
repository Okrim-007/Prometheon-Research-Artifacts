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
    """Prompt user for expense details and return them."""
    print("\n--- Add New Expense ---")
    date = input("Date (YYYY-MM-DD) [press Enter for today]: ").strip()
    if not date:
        from datetime import datetime
        date = datetime.now().strftime("%Y-%m-%d")
    
    while True:
        try:
            amount = float(input("Amount: ").strip())
            if amount <= 0:
                print("Amount must be positive. Try again.")
                continue
            break
        except ValueError:
            print("Invalid amount. Please enter a number.")
    
    category = input("Category (e.g., Food, Transport, Entertainment): ").strip()
    if not category:
        category = "Uncategorized"
    
    description = input("Description (optional): ").strip()
    
    return date, amount, category, description

def display_expenses(expenses):
    """Display all expenses in a formatted table."""
    print("\n" + "="*80)
    print("ALL EXPENSES")
    print("="*80)
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    print(f"{'ID':<5} {'Date':<12} {'Amount':<10} {'Category':<20} {'Description':<30}")
    print("-"*80)
    for expense in expenses:
        exp_id, date, amount, category, description = expense
        description = description or ""
        print(f"{exp_id:<5} {date:<12} ${amount:<9.2f} {category:<20} {description:<30}")
    print("="*80)

def display_summary(summary, grand_total):
    """Display expense summary by category."""
    print("\n" + "="*70)
    print("EXPENSE SUMMARY BY CATEGORY")
    print("="*70)
    
    if not summary:
        print("No expenses recorded yet.")
        return
    
    print(f"{'Category':<20} {'Count':<10} {'Total':<15} {'Average':<15}")
    print("-"*70)
    for row in summary:
        category, count, total, average = row
        print(f"{category:<20} {count:<10} ${total:<14.2f} ${average:<14.2f}")
    
    print("="*70)
    total_count, total_amount = grand_total
    print(f"{'GRAND TOTAL':<20} {total_count:<10} ${total_amount:<14.2f}")
    print("="*70)
