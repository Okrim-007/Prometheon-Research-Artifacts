from datetime import datetime
from decimal import Decimal
from src.service import ExpenseService, SummaryService
from src.formatter import format_expense_table, format_summary_table, format_message
from src.models import validate_expense, validate_category

class CLI:
    def __init__(self):
        self.expense_service = ExpenseService()
        self.summary_service = SummaryService()
    
    def show_menu(self):
        print("\n=== Expense Tracker ===")
        print("1. Record Expense")
        print("2. List Expenses")
        print("3. View Summary")
        print("4. Exit")
        return input("Choose option: ").strip()
    
    def record_expense(self):
        print("\n--- Record Expense ---")
        category = input("Category: ").strip()
        is_valid, msg = validate_category(category)
        if not is_valid:
            print(format_message(msg, "error"))
            return
        
        amount = input("Amount: ").strip()
        description = input("Description: ").strip()
        date = input("Date (YYYY-MM-DD) [today]: ").strip() or datetime.now().strftime("%Y-%m-%d")
        
        is_valid, msg = validate_expense(amount, description, date)
        if not is_valid:
            print(format_message(msg, "error"))
            return
        
        try:
            exp = self.expense_service.record_expense(category, Decimal(amount), description, date)
            print(format_message(f"Expense recorded: {category} ${amount}", "success"))
        except Exception as e:
            print(format_message(str(e), "error"))
    
    def list_expenses(self):
        print("\n--- List Expenses ---")
        category = input("Filter by category (leave empty for all): ").strip() or None
        expenses = self.expense_service.list_expenses(category)
        print("\n" + format_expense_table(expenses))
    
    def view_summary(self):
        print("\n--- Summary ---")
        summaries = self.summary_service.get_summary()
        total = self.summary_service.get_total()
        print("\n" + format_summary_table(summaries, str(total)))
    
    def run(self):
        while True:
            choice = self.show_menu()
            if choice == "1":
                self.record_expense()
            elif choice == "2":
                self.list_expenses()
            elif choice == "3":
                self.view_summary()
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print(format_message("Invalid option", "error"))

def run_cli():
    cli = CLI()
    cli.run()

def main():
    run_cli()
