import sys
from database import init_database
from expense_repository import add_expense, get_all_expenses, get_expense_summary
from expense_validator import validate_expense_data
from cli_interface import show_menu, prompt_expense_details, display_expenses, display_summary

def main():
    """Main application entry point."""
    # Initialize database
    init_database()
    
    while True:
        choice = show_menu()
        
        if choice == '1':
            # Add expense
            expense_data = prompt_expense_details()
            is_valid, error_msg, parsed_data = validate_expense_data(
                expense_data['date'],
                expense_data['category'],
                expense_data['amount'],
                expense_data['description']
            )
            
            if is_valid:
                expense_id = add_expense(
                    parsed_data['date'],
                    parsed_data['category'],
                    parsed_data['amount'],
                    parsed_data['description']
                )
                print(f"\n✓ Expense added successfully (ID: {expense_id})")
            else:
                print(f"\n✗ Error: {error_msg}")
        
        elif choice == '2':
            # View all expenses
            expenses = get_all_expenses()
            display_expenses(expenses)
        
        elif choice == '3':
            # View summary
            summary, grand_total = get_expense_summary()
            display_summary(summary, grand_total)
        
        elif choice == '4':
            # Exit
            print("\nGoodbye!")
            sys.exit(0)
        
        else:
            print("\n✗ Invalid choice. Please enter 1-4.")

if __name__ == '__main__':
    main()
