import sys
from src.csv_processor import read_csv_file
from src.validator import validate_transaction
from src.audit import create_audit_entry
from src.database import Database, init_database, store_transaction, store_validation_error, store_audit_entry
from src.report_generator import generate_compliance_report, format_report


def main():
    if len(sys.argv) < 2:
        print("Usage: python -m src.main <csv_file_path>")
        sys.exit(1)

    csv_file_path = sys.argv[1]
    db_path = "compliance.db"

    # Initialize database
    init_database(db_path)

    with Database(db_path) as db:
        # Create audit entry for process start
        audit_entry = create_audit_entry(
            operation="process_start",
            details=f"Starting CSV processing for file: {csv_file_path}"
        )
        store_audit_entry(db, audit_entry)

        # Read CSV file
        transactions, csv_errors = read_csv_file(csv_file_path)
        
        audit_entry = create_audit_entry(
            operation="csv_read",
            details=f"Read {len(transactions)} transactions, {len(csv_errors)} CSV parsing errors"
        )
        store_audit_entry(db, audit_entry)

        # Store CSV parsing errors
        for error in csv_errors:
            store_validation_error(db, error)

        # Validate and store transactions
        valid_count = 0
        invalid_count = 0

        for transaction in transactions:
            validation_errors = validate_transaction(transaction)
            
            if validation_errors:
                invalid_count += 1
                for error in validation_errors:
                    store_validation_error(db, error)
            else:
                valid_count += 1
                store_transaction(db, transaction)

        audit_entry = create_audit_entry(
            operation="validation_complete",
            details=f"Validated {len(transactions)} transactions: {valid_count} valid, {invalid_count} invalid"
        )
        store_audit_entry(db, audit_entry)

        # Generate compliance report
        report = generate_compliance_report(db)
        formatted_report = format_report(report)

        audit_entry = create_audit_entry(
            operation="report_generated",
            details="Compliance report generated successfully"
        )
        store_audit_entry(db, audit_entry)

        # Output report
        print(formatted_report)

        # Save report to file
        report_file = "compliance_report.txt"
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(formatted_report)

        audit_entry = create_audit_entry(
            operation="process_complete",
            details=f"Processing complete. Report saved to {report_file}"
        )
        store_audit_entry(db, audit_entry)

        print(f"\nReport saved to: {report_file}")


if __name__ == "__main__":
    main()
