import sys
from src.csv_loader import load_transactions_from_csv
from src.validator import validate_transaction
from src.audit import log_audit_entry
from src.report_generator import generate_compliance_report
from src.output import write_report_to_file

def main():
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <input_csv_file> <output_report_file>")
        sys.exit(1)

    input_csv = sys.argv[1]
    output_report = sys.argv[2]

    transactions = load_transactions_from_csv(input_csv)

    audit_trail = []
    for tr in transactions:
        validate_transaction(tr)
        event = 'Validated'
        details = None
        if tr.validation_errors:
            event = 'ValidationFailed'
            details = '; '.join(tr.validation_errors)
        audit_entry = log_audit_entry(tr, event, details)
        audit_trail.append(audit_entry)

    report = generate_compliance_report(transactions, audit_trail)

    write_report_to_file(report, output_report)

if __name__ == "__main__":
    main()