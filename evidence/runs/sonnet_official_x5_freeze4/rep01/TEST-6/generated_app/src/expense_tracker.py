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
            details = prompt_expense_details()
            is_valid, error_msg, parsed_data = validate_expense_data(
                details['date'],
                details['category'],
                details['amount'],
                details['description']
            )
            
            if is_valid:
                expense_id = add_expense(
                    parsed_data['date'],
                    parsed_data['category'],
                    parsed_data['amount'],
                    parsed_data['description']
                )
                print(f"\nExpense added successfully! (ID: {expense_id})")
            else:
                print(f"\nError: {error_msg}")
        
        elif choice == '2':
            # View all expenses
            expenses = get_all_expenses()
            display_expenses(expenses)
        
        elif choice == '3':
            # View summary
            summary = get_expense_summary()
            display_summary(summary)
        
        elif choice == '4':
            # Exit
            print("\nGoodbye!")
            break
        
        else:
            print("\nInvalid choice. Please enter 1-4.")

if __name__ == "__main__":
    main()
