import argparse
from src.csv_loader import load_transactions
from src.validation import validate_transaction
from src.audit import AuditTrailManager
from src.report import generate_compliance_report, write_report_to_file

def main():
    parser = argparse.ArgumentParser(description='Process financial transactions CSV and generate compliance report.')
    parser.add_argument('input_csv', help='Path to input CSV file containing transactions')
    parser.add_argument('output_report', help='Path to output compliance report JSON file')
    parser.add_argument('--audit-db', help='Optional SQLite DB file for audit trail persistence', default=None)

    args = parser.parse_args()

    audit_manager = AuditTrailManager(db_path=args.audit_db)

    audit_manager.log_audit_entry('start_processing', f'Start processing file {args.input_csv}')

    transactions = load_transactions(args.input_csv)
    audit_manager.log_audit_entry('load_transactions', f'Loaded {len(transactions)} transactions')

    validation_results = []
    for tx in transactions:
        is_valid, errors = validate_transaction(tx)
        validation_results.append((is_valid, errors))

    audit_manager.log_audit_entry('validation_complete', f'Validated {len(transactions)} transactions')

    report = generate_compliance_report(transactions, validation_results, audit_manager)

    write_report_to_file(report, args.output_report)

    audit_manager.log_audit_entry('report_written', f'Report written to {args.output_report}')

    audit_manager.log_audit_entry('end_processing', 'Processing completed')

    audit_manager.close()

if __name__ == '__main__':
    main()
