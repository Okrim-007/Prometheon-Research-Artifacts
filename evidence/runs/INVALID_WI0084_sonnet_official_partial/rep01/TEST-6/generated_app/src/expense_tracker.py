from src.database import init_database
from src.expense_service import add_expense, get_all_expenses, get_expense_summary
from src.ui import display_menu, prompt_expense_details, display_expenses, display_summary

def main():
    """Main application entry point."""
    init_database()
    
    while True:
        choice = display_menu()
        
        if choice == "1":
            date, amount, category, description = prompt_expense_details()
            expense_id = add_expense(date, amount, category, description)
            print(f"\nExpense added successfully! (ID: {expense_id})")
        
        elif choice == "2":
            expenses = get_all_expenses()
            display_expenses(expenses)
        
        elif choice == "3":
            summary, grand_total = get_expense_summary()
            display_summary(summary, grand_total)
        
        elif choice == "4":
            print("\nThank you for using Expense Tracker. Goodbye!")
            break
        
        else:
            print("\nInvalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()
