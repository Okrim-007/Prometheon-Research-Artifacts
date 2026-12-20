import argparse
from datetime import datetime
from src.csv_loader import load_transactions
from src.validation import validate_transaction
from src.audit import AuditTrailLogger
from src.report import generate_compliance_report, save_report

def main() -> None:
    parser = argparse.ArgumentParser(description='Process financial transactions CSV and generate compliance report.')
    parser.add_argument('input_csv', help='Path to input CSV file containing transactions')
    parser.add_argument('output_report', help='Path to output compliance report JSON file')
    args = parser.parse_args()

    audit_logger = AuditTrailLogger()
    audit_logger.log('start_processing', f'Start processing file {args.input_csv}')

    transactions = load_transactions(args.input_csv)
    audit_logger.log('load_transactions', f'Loaded {len(transactions)} transactions')

    report = generate_compliance_report(transactions, audit_logger)

    save_report(report, args.output_report)
    audit_logger.log('save_report', f'Report saved to {args.output_report}')

    audit_logger.log('end_processing', 'Processing completed')

    # Optionally print audit trail to stdout
    for entry in audit_logger.get_entries():
        print(f'[{entry.timestamp.isoformat()}] {entry.action}: {entry.details}')

if __name__ == '__main__':
    main()
