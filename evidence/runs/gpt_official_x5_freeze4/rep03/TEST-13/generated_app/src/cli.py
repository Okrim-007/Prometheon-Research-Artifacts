import sys
import os
import uuid
from src.csv_loader import load_transactions_from_csv
from src.validator import validate_transaction
from src.audit_trail import AuditTrailManager
from src.report_generator import generate_compliance_report

def main():
    if len(sys.argv) < 3:
        print("Usage: python -m src.cli <input_csv_file> <output_dir> [audit_db_path]")
        sys.exit(1)

    input_csv = sys.argv[1]
    output_dir = sys.argv[2]
    audit_db_path = sys.argv[3] if len(sys.argv) > 3 else None

    if not os.path.isfile(input_csv):
        print(f"Input CSV file does not exist: {input_csv}")
        sys.exit(1)

    audit_manager = AuditTrailManager(db_path=audit_db_path)

    audit_manager.add_entry("START_PROCESS", f"Started processing file {input_csv}")

    transactions = load_transactions_from_csv(input_csv)
    audit_manager.add_entry("LOAD_TRANSACTIONS", f"Loaded {len(transactions)} transactions")

    validation_results = []
    for tx in transactions:
        valid, errors = validate_transaction(tx)
        validation_results.append((valid, errors))
        if valid:
            audit_manager.add_entry("VALIDATE_TRANSACTION", f"Transaction {tx.transaction_id} valid")
        else:
            audit_manager.add_entry("VALIDATE_TRANSACTION", f"Transaction {tx.transaction_id} invalid: {errors}")

    report_id = str(uuid.uuid4())
    report = generate_compliance_report(report_id, transactions, validation_results, audit_manager, output_dir)

    audit_manager.add_entry("GENERATE_REPORT", f"Generated report {report_id}")
    audit_manager.add_entry("END_PROCESS", f"Finished processing file {input_csv}")

    print(f"Compliance report generated: {os.path.join(output_dir, f'compliance_report_{report_id}.json')}")

if __name__ == '__main__':
    main()
