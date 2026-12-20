from datetime import datetime
from decimal import Decimal
from src.service import ExpenseService, CategoryService, SummaryService
from src.formatter import format_expense_table, format_summary_table, format_message
from src.models import validate_expense, validate_category

def run_cli():
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Record Expense")
        print("2. List Expenses")
        print("3. View Summary")
        print("4. Manage Categories")
        print("5. Exit")
        
        choice = input("\nSelect option: ").strip()
        
        if choice == "1":
            record_expense_menu()
        elif choice == "2":
            list_expenses_menu()
        elif choice == "3":
            view_summary_menu()
        elif choice == "4":
            manage_categories_menu()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print(format_message("Invalid option", "error"))

def record_expense_menu():
    categories = CategoryService.list_categories()
    if not categories:
        print(format_message("No categories available. Create one first.", "error"))
        return
    
    print("\n=== Record Expense ===")
    print("Available categories:")
    for cat in categories:
        print(f"  {cat.id}. {cat.name}")
    
    try:
        cat_id = int(input("Select category ID: ").strip())
        if not any(c.id == cat_id for c in categories):
            print(format_message("Invalid category ID", "error"))
            return
        
        amount_str = input("Amount: ").strip()
        description = input("Description: ").strip()
        date_str = input("Date (YYYY-MM-DD) [today]: ").strip() or datetime.now().strftime("%Y-%m-%d")
        
        valid, msg = validate_expense(amount_str, description, date_str)
        if not valid:
            print(format_message(msg, "error"))
            return
        
        amount = Decimal(amount_str)
        ExpenseService.record_expense(cat_id, amount, description, date_str)
        print(format_message(f"Expense recorded: ${amount} in {[c.name for c in categories if c.id == cat_id][0]}", "success"))
    except ValueError:
        print(format_message("Invalid input", "error"))

def list_expenses_menu():
    expenses = ExpenseService.list_expenses()
    categories = CategoryService.list_categories()
    cat_map = {c.id: c.name for c in categories}
    
    print("\n=== Expenses ===")
    print(format_expense_table(expenses, cat_map))

def view_summary_menu():
    summaries = SummaryService.get_summary()
    print("\n=== Summary ===")
    print(format_summary_table(summaries))

def manage_categories_menu():
    while True:
        print("\n=== Manage Categories ===")
        print("1. Add Category")
        print("2. List Categories")
        print("3. Back")
        
        choice = input("Select option: ").strip()
        
        if choice == "1":
            name = input("Category name: ").strip()
            valid, msg = validate_category(name)
            if not valid:
                print(format_message(msg, "error"))
                continue
            
            existing = CategoryService.get_category_by_name(name)
            if existing:
                print(format_message("Category already exists", "error"))
                continue
            
            CategoryService.create_category(name)
            print(format_message(f"Category '{name}' created", "success"))
        elif choice == "2":
            categories = CategoryService.list_categories()
            if not categories:
                print("No categories found.")
            else:
                print("\nCategories:")
                for cat in categories:
                    print(f"  {cat.id}. {cat.name}")
        elif choice == "3":
            break
        else:
            print(format_message("Invalid option", "error"))

def main():
    run_cli()
