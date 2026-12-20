from src.database import init_database
from src.ui import show_main_menu, get_date_input, get_category_input, get_description_input, get_amount_input, display_expenses, display_summary, show_message
from src.expense_service import add_expense, list_expenses, get_summary, get_categories
from src.validators import validate_date, validate_amount, validate_category_name, validate_description

def main():
    init_database()
    
    while True:
        show_main_menu()
        choice = input('\nEnter your choice (1-4): ').strip()
        
        if choice == '1':
            date = get_date_input()
            if not validate_date(date):
                show_message('Invalid date format. Use YYYY-MM-DD.')
                continue
            
            categories = get_categories()
            category = get_category_input(categories)
            if not validate_category_name(category):
                show_message('Invalid category.')
                continue
            
            description = get_description_input()
            if not validate_description(description):
                show_message('Invalid description.')
                continue
            
            amount = get_amount_input()
            if not validate_amount(amount):
                show_message('Invalid amount. Must be a positive number.')
                continue
            
            if add_expense(date, category, description, amount):
                show_message('Expense added successfully.')
            else:
                show_message('Failed to add expense.')
        
        elif choice == '2':
            expenses = list_expenses()
            display_expenses(expenses)
        
        elif choice == '3':
            summary = get_summary()
            display_summary(summary)
        
        elif choice == '4':
            show_message('Goodbye!')
            break
        
        else:
            show_message('Invalid choice. Please try again.')

if __name__ == '__main__':
    main()
