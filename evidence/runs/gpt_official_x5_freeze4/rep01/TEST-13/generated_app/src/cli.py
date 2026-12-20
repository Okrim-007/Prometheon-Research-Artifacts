import sys
import os
from src.csv_loader import load_transactions_from_csv
from src.validator import validate_transaction
from src.audit import AuditTrailManager
from src.report_generator import generate_compliance_report, write_report_to_file

def main():
    if len(sys.argv) < 3:
        print('Usage: python cli.py <input_csv> <output_report_json> [--audit-db <audit_db_path>]')
        sys.exit(1)

    input_csv = sys.argv[1]
    output_report = sys.argv[2]
    audit_db_path = None
    if '--audit-db' in sys.argv:
        idx = sys.argv.index('--audit-db')
        if idx + 1 < len(sys.argv):
            audit_db_path = sys.argv[idx + 1]

    if not os.path.isfile(input_csv):
        print(f'Input CSV file not found: {input_csv}')
        sys.exit(1)

    audit_manager = AuditTrailManager(db_path=audit_db_path)

    audit_manager.add_entry('START_PROCESSING', f'Start processing file {input_csv}')

    transactions = load_transactions_from_csv(input_csv)
    audit_manager.add_entry('LOADED_TRANSACTIONS', f'Loaded {len(transactions)} transactions')

    for tr in transactions:
        validate_transaction(tr)

    audit_manager.add_entry('VALIDATION_COMPLETE', f'Validated {len(transactions)} transactions')

    report = generate_compliance_report(transactions, audit_manager.entries)

    write_report_to_file(report, output_report)

    audit_manager.add_entry('REPORT_WRITTEN', f'Report written to {output_report}')

    audit_manager.add_entry('END_PROCESSING', 'Processing completed')

    audit_manager.close()

if __name__ == '__main__':
    main()