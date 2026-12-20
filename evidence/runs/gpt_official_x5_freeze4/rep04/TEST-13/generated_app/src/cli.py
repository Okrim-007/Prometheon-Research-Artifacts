import sys
from datetime import datetime
from src.csv_loader import load_transactions_from_csv
from src.validator import validate_transaction
from src.audit import log_audit_entry, get_audit_trail
from src.report_generator import generate_compliance_report, write_report_to_file

def main():
    if len(sys.argv) < 3:
        print('Usage: python -m src.cli <input_csv_file> <output_report_file>')
        sys.exit(1)

    input_csv = sys.argv[1]
    output_report = sys.argv[2]

    # Load transactions
    log_audit_entry('LOAD_START', f'Start loading transactions from {input_csv}')
    transactions = load_transactions_from_csv(input_csv)
    log_audit_entry('LOAD_END', f'Loaded {len(transactions)} transactions from {input_csv}')

    # Validate transactions
    log_audit_entry('VALIDATION_START', 'Start validating transactions')
    for tr in transactions:
        validate_transaction(tr)
    log_audit_entry('VALIDATION_END', 'Completed validating transactions')

    # Get audit trail so far
    audit_trail = get_audit_trail()

    # Generate compliance report
    log_audit_entry('REPORT_GENERATION_START', 'Start generating compliance report')
    report = generate_compliance_report(transactions, audit_trail)
    log_audit_entry('REPORT_GENERATION_END', 'Compliance report generated')

    # Write report to file
    write_report_to_file(report, audit_trail, output_report)
    log_audit_entry('REPORT_WRITE', f'Report written to {output_report}')

    print(f'Compliance report generated and saved to {output_report}')


if __name__ == '__main__':
    main()
