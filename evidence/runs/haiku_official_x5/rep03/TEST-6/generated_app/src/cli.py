import sys
from datetime import datetime
from decimal import Decimal
from src.database import init_database
from src.service import ExpenseService, SummaryService
from src.formatter import format_expense_table, format_summary_table, format_message

def run_cli():
    init_database()
    expense_service = ExpenseService()
    summary_service = SummaryService()
    
    while True:
        print('\n=== Expense Tracker ===')
        print('1. Record expense')
        print('2. List expenses')
        print('3. View summary')
        print('4. Exit')
        
        choice = input('\nSelect option (1-4): ').strip()
        
        if choice == '1':
            category = input('Category: ').strip()
            try:
                amount = Decimal(input('Amount: ').strip())
            except:
                print(format_message('Invalid amount', 'error'))
                continue
            description = input('Description: ').strip()
            date = input('Date (YYYY-MM-DD) [today]: ').strip() or datetime.now().date().isoformat()
            
            success, msg = expense_service.record_expense(category, amount, description, date)
            print(format_message(msg, 'success' if success else 'error'))
        
        elif choice == '2':
            expenses = expense_service.list_expenses()
            print('\n' + format_expense_table(expenses))
        
        elif choice == '3':
            summaries = summary_service.get_summary()
            print('\n' + format_summary_table(summaries))
        
        elif choice == '4':
            print('Goodbye!')
            break
        
        else:
            print(format_message('Invalid option', 'error'))

def main():
    try:
        run_cli()
    except KeyboardInterrupt:
        print('\nInterrupted by user')
        sys.exit(0)
    except Exception as e:
        print(f'Error: {e}')
        sys.exit(1)

if __name__ == '__main__':
    main()
