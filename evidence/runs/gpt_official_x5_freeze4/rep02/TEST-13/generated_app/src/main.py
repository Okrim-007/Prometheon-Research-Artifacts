import argparse
from datetime import datetime
from src.csv_loader import load_transactions
from src.validation import validate_transaction
from src.audit import log_audit_entry
from src.report import generate_compliance_report, save_report

def main():
    parser = argparse.ArgumentParser(description='Batch process financial transactions for compliance reporting.')
    parser.add_argument('input_csv', help='Path to input CSV file containing transactions')
    parser.add_argument('output_report', help='Path to output compliance report JSON file')
    args = parser.parse_args()

    audit_trail = []
    audit_trail.append(log_audit_entry('START_PROCESS', f'Start processing file {args.input_csv}'))

    transactions = load_transactions(args.input_csv)
    audit_trail.append(log_audit_entry('LOAD_TRANSACTIONS', f'Loaded {len(transactions)} transactions'))

    validation_errors = []
    for t in transactions:
        errors = validate_transaction(t)
        if errors:
            validation_errors.extend(errors)
            audit_trail.append(log_audit_entry('VALIDATION_ERROR', f'Transaction {t.transaction_id}: {"; ".join(errors)}'))

    audit_trail.append(log_audit_entry('VALIDATION_COMPLETE', f'Validation completed with {len(validation_errors)} errors'))

    report = generate_compliance_report(transactions, validation_errors, audit_trail)
    save_report(report, args.output_report)

    audit_trail.append(log_audit_entry('REPORT_SAVED', f'Report saved to {args.output_report}'))
    audit_trail.append(log_audit_entry('END_PROCESS', 'Processing completed'))

if __name__ == '__main__':
    main()
