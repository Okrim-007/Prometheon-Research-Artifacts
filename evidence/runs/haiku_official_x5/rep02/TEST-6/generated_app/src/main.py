import sys
from decimal import Decimal
from src.database import init_database
from src.service import ExpenseService, CategoryService, SummaryService
from src.ui import (
    display_table, display_summary, prompt_expense_input, prompt_filter_options,
    format_currency, display_categories, display_expenses
)

def show_menu() -> str:
    """Display main menu and get user choice."""
    print("\n=== Expense Tracker ===")
    print("1. Add Category")
    print("2. List Categories")
    print("3. Record Expense")
    print("4. List Expenses")
    print("5. View Summary")
    print("6. Delete Expense")
    print("7. Delete Category")
    print("8. Exit")
    return input("\nSelect option (1-8): ").strip()

def run_application() -> None:
    """Run the main application loop."""
    init_database()
    expense_service = ExpenseService()
    category_service = CategoryService()
    summary_service = SummaryService()
    
    while True:
        choice = show_menu()
        
        if choice == '1':
            name = input("Category name: ").strip()
            description = input("Description (optional): ").strip() or None
            try:
                cat_id = category_service.create_category(name, description)
                print(f"Category created with ID: {cat_id}")
            except ValueError as e:
                print(f"Error: {e}")
        
        elif choice == '2':
            categories = category_service.list_categories()
            display_categories(categories)
        
        elif choice == '3':
            data = prompt_expense_input()
            if data:
                try:
                    exp_id = expense_service.record_expense(
                        category_id=data['category_id'],
                        amount=data['amount'],
                        date=data['date'],
                        description=data['description']
                    )
                    print(f"Expense recorded with ID: {exp_id}")
                except ValueError as e:
                    print(f"Error: {e}")
        
        elif choice == '4':
            filters = prompt_filter_options()
            expenses = expense_service.list_expenses(
                start_date=filters['start_date'],
                end_date=filters['end_date'],
                category_id=filters['category_id']
            )
            display_expenses(expenses)
        
        elif choice == '5':
            filters = prompt_filter_options()
            summary = summary_service.get_summary(
                start_date=filters['start_date'],
                end_date=filters['end_date'],
                category_id=filters['category_id']
            )
            categories = {c.id: c.name for c in category_service.list_categories()}
            display_summary(summary, categories)
        
        elif choice == '6':
            try:
                exp_id = int(input("Expense ID to delete: "))
                if expense_service.delete_expense(exp_id):
                    print("Expense deleted.")
                else:
                    print("Expense not found.")
            except ValueError:
                print("Invalid ID.")
        
        elif choice == '7':
            try:
                cat_id = int(input("Category ID to delete: "))
                if category_service.delete_category(cat_id):
                    print("Category deleted.")
                else:
                    print("Category not found.")
            except ValueError:
                print("Invalid ID.")
        
        elif choice == '8':
            print("Goodbye!")
            sys.exit(0)
        
        else:
            print("Invalid option. Please try again.")

def main() -> None:
    """Application entry point."""
    try:
        run_application()
    except KeyboardInterrupt:
        print("\nApplication interrupted.")
        sys.exit(0)
    except Exception as e:
        print(f"Fatal error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
