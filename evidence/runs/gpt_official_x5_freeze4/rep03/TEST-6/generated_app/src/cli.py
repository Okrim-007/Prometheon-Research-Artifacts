import sys
from src.data_access import add_expense, get_expense_summary
from src.business_logic import validate_expense_data, aggregate_expenses_by_category, aggregate_expenses_by_date


def _print_usage():
    print('Usage:')
    print('  python cli.py add <date YYYY-MM-DD> <category> <amount> [description]')
    print('  python cli.py summary')
    print('  python cli.py summary category')
    print('  python cli.py summary date')


def main():
    args = sys.argv[1:]
    if not args:
        _print_usage()
        return

    command = args[0].lower()

    if command == 'add':
        if len(args) < 4:
            print('Error: Missing arguments for add command.')
            _print_usage()
            return
        date = args[1]
        category = args[2]
        try:
            amount = float(args[3])
        except ValueError:
            print('Error: Amount must be a number.')
            return
        description = ' '.join(args[4:]) if len(args) > 4 else None

        valid, error_msg = validate_expense_data(date, category, amount, description)
        if not valid:
            print(f'Error: {error_msg}')
            return

        expense_id = add_expense(date, category.lower(), amount, description)
        print(f'Expense added with ID {expense_id}.')

    elif command == 'summary':
        if len(args) == 1:
            summary = get_expense_summary()
            print(f'Total expenses: {summary["count"]} entries, amount: {summary["total_amount"]:.2f}')
        elif len(args) == 2:
            subcommand = args[1].lower()
            if subcommand == 'category':
                agg = aggregate_expenses_by_category()
                print('Expenses by category:')
                for cat, total in sorted(agg.items()):
                    print(f'  {cat}: {total:.2f}')
            elif subcommand == 'date':
                agg = aggregate_expenses_by_date()
                print('Expenses by date:')
                for dt, total in sorted(agg.items()):
                    print(f'  {dt}: {total:.2f}')
            else:
                print(f'Unknown summary subcommand: {subcommand}')
                _print_usage()
        else:
            _print_usage()
    else:
        print(f'Unknown command: {command}')
        _print_usage()

if __name__ == '__main__':
    main()
