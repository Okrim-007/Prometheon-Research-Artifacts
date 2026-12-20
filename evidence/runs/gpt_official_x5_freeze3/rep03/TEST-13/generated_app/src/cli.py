import sys
from src.csv_loader import load_transactions_from_csv
from src.validator import validate_transaction
from src.audit import AuditTrailManager
from src.report_generator import generate_compliance_report, write_report_to_file


def main() -> None:
    if len(sys.argv) < 3:
        print('Usage: python cli.py <input_csv_file> <output_report_file> [<audit_db_file>]')
        sys.exit(1)

    input_csv = sys.argv[1]
    output_report = sys.argv[2]
    audit_db = sys.argv[3] if len(sys.argv) > 3 else None

    audit_manager = AuditTrailManager(db_path=audit_db)

    transactions = load_transactions_from_csv(input_csv)
    audit_manager.add_entry('load_transactions', None, f'Loaded {len(transactions)} transactions from {input_csv}')

    for transaction in transactions:
        validate_transaction(transaction)
        audit_manager.add_entry(
            'validate_transaction',
            transaction.transaction_id,
            'Valid' if not transaction.validation_errors else f'Errors: {transaction.validation_errors}'
        )

    report = generate_compliance_report(transactions, audit_manager.get_all_entries())
    write_report_to_file(report, output_report)
    audit_manager.add_entry('write_report', None, f'Report written to {output_report}')

    print(f'Processing complete. Report saved to {output_report}')
