import sys
from database import init_database
from expense_repository import add_expense, get_all_expenses, get_expense_summary
from expense_validator import validate_expense_data
from cli_interface import show_menu, prompt_expense_details, display_expenses, display_summary


def handle_add_expense():
    """Handle the add expense workflow."""
    expense_data = prompt_expense_details()
    
    is_valid, error_msg, parsed_data = validate_expense_data(
        expense_data['date'],
        expense_data['category'],
        expense_data['amount'],
        expense_data['description']
    )
    
    if not is_valid:
        print(f"\nError: {error_msg}")
        return
    
    expense_id = add_expense(
        parsed_data['date'],
        parsed_data['category'],
        parsed_data['amount'],
        parsed_data['description']
    )
    
    print(f"\nExpense added successfully! (ID: {expense_id})")


def handle_view_expenses():
    """Handle the view all expenses workflow."""
    expenses = get_all_expenses()
    display_expenses(expenses)


def handle_view_summary():
    """Handle the view summary workflow."""
    summary, grand_total = get_expense_summary()
    display_summary(summary, grand_total)


def main():
    """Main application entry point."""
    print("Initializing Expense Tracker...")
    init_database()
    
    while True:
        choice = show_menu()
        
        if choice == '1':
            handle_add_expense()
        elif choice == '2':
            handle_view_expenses()
        elif choice == '3':
            handle_view_summary()
        elif choice == '4':
            print("\nGoodbye!")
            sys.exit(0)
        else:
            print("\nInvalid choice. Please enter 1-4.")


if __name__ == '__main__':
    main()
