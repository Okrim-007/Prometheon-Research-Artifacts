import sys
from src.csv_loader import load_transactions_from_csv
from src.validator import validate_transaction
from src.audit import log_audit_entry
from src.report_generator import generate_compliance_report, write_report_to_file


def main():
    if len(sys.argv) != 3:
        print('Usage: python -m src.cli <input_csv_file> <output_report_file>')
        sys.exit(1)

    input_csv = sys.argv[1]
    output_report = sys.argv[2]

    transactions = load_transactions_from_csv(input_csv)

    audit_entries = []
    for transaction in transactions:
        validate_transaction(transaction)
        audit_entry = log_audit_entry(transaction)
        audit_entries.append(audit_entry)

    report = generate_compliance_report(transactions, audit_entries)
    write_report_to_file(report, output_report)
    print(f'Report written to {output_report}')


if __name__ == '__main__':
    main()
