import sys
import uuid
from src.csv_loader import load_transactions_from_csv
from src.validator import validate_transaction
from src.audit import log_audit_entry
from src.report_generator import generate_compliance_report
from src.output import write_report_to_file

def main() -> None:
    if len(sys.argv) != 3:
        print('Usage: python -m src.cli <input_csv_file> <output_report_file>')
        sys.exit(1)

    input_csv = sys.argv[1]
    output_report = sys.argv[2]

    transactions = load_transactions_from_csv(input_csv)

    validated_transactions = []
    audit_entries = []

    for tr in transactions:
        validated = validate_transaction(tr)
        validated_transactions.append(validated)
        action = 'VALIDATED'
        if validated.validation_errors:
            action = 'VALIDATION_FAILED'
        audit_entry = log_audit_entry(action=action, transaction_id=validated.transaction_id,
                                      details='; '.join(validated.validation_errors) if validated.validation_errors else None)
        audit_entries.append(audit_entry)

    report_id = str(uuid.uuid4())
    report = generate_compliance_report(validated_transactions, audit_entries, report_id)

    write_report_to_file(report, output_report)

    print(f'Compliance report generated: {output_report}')
