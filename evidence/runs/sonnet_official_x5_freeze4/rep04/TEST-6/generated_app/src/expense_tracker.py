import sys
from database import init_database
from expense_repository import add_expense, get_all_expenses, get_expense_summary
from cli_interface import display_menu, prompt_expense_details, display_expenses, display_summary
from validation import validate_amount, validate_date, validate_category, validate_description

def main():
    """Main application entry point."""
    # Initialize database
    init_database()
    
    while True:
        display_menu()
        
        try:
            choice = input("\nSelect an option (1-4): ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nExiting...")
            sys.exit(0)
        
        if choice == '1':
            # Add expense
            details = prompt_expense_details()
            if details is None:
                continue
            
            # Validate inputs
            valid_date, date_value = validate_date(details['date'])
            if not valid_date:
                print(f"Error: {date_value}")
                continue
            
            valid_amount, amount_value = validate_amount(details['amount'])
            if not valid_amount:
                print(f"Error: {amount_value}")
                continue
            
            valid_category, category_value = validate_category(details['category'])
            if not valid_category:
                print(f"Error: {category_value}")
                continue
            
            valid_description, description_value = validate_description(details['description'])
            if not valid_description:
                print(f"Error: {description_value}")
                continue
            
            # Add to database
            expense_id = add_expense(date_value, amount_value, category_value, description_value)
            print(f"\nExpense added successfully! (ID: {expense_id})")
        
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
            sys.exit(0)
        
        else:
            print("\nInvalid option. Please select 1-4.")

if __name__ == '__main__':
    main()
