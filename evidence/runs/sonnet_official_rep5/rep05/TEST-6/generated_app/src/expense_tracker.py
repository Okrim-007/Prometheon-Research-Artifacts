from database import initialize_database
from expense_repository import add_expense, get_all_expenses, get_expense_summary
from ui import display_menu, prompt_expense_details, display_expenses, display_summary


def handle_add_expense():
    """Handle the add expense workflow."""
    try:
        details = prompt_expense_details()
        if details:
            date, amount, category, description = details
            expense_id = add_expense(date, amount, category, description)
            print(f"\nExpense added successfully! (ID: {expense_id})")
    except Exception as e:
        print(f"\nError adding expense: {e}")


def handle_view_expenses():
    """Handle the view all expenses workflow."""
    try:
        expenses = get_all_expenses()
        display_expenses(expenses)
    except Exception as e:
        print(f"\nError retrieving expenses: {e}")


def handle_view_summary():
    """Handle the view summary workflow."""
    try:
        summary = get_expense_summary()
        display_summary(summary)
    except Exception as e:
        print(f"\nError generating summary: {e}")


def main():
    """Main application entry point."""
    # Initialize database
    try:
        initialize_database()
    except Exception as e:
        print(f"Error initializing database: {e}")
        return
    
    # Main application loop
    while True:
        choice = display_menu()
        
        if choice == "1":
            handle_add_expense()
        elif choice == "2":
            handle_view_expenses()
        elif choice == "3":
            handle_view_summary()
        elif choice == "4":
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid choice. Please enter 1-4.")


if __name__ == "__main__":
    main()
