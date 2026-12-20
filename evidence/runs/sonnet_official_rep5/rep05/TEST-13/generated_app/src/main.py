import sys
import os
from src.csv_processor import process_csv_file
from src.database import Database, initialize_database, store_audit_entry
from src.report_generator import generate_compliance_report
from src.models import AuditEntry
from src.utils import get_iso_timestamp


def main():
    if len(sys.argv) != 3:
        print('Usage: python -m src.main <csv_input_path> <report_output_path>')
        sys.exit(1)

    csv_input_path = sys.argv[1]
    report_output_path = sys.argv[2]

    # Validate input file exists
    if not os.path.exists(csv_input_path):
        print(f'Error: Input file not found: {csv_input_path}')
        sys.exit(1)

    try:
        # Initialize database
        db_path = 'compliance.db'
        initialize_database(db_path)

        # Process CSV file
        with Database(db_path) as db:
            print(f'Processing CSV file: {csv_input_path}')
            valid_count, invalid_count = process_csv_file(csv_input_path, db)
            print(f'Valid transactions: {valid_count}')
            print(f'Invalid transactions: {invalid_count}')

            # Generate compliance report
            print(f'Generating compliance report: {report_output_path}')
            report = generate_compliance_report(db, report_output_path)

            # Store audit entry for report generation
            audit_entry = AuditEntry(
                timestamp=get_iso_timestamp(),
                action='generate_report',
                details=f'Generated compliance report to {report_output_path}',
                record_count=None
            )
            store_audit_entry(db, audit_entry)

        print('Processing complete.')
        print(f'Report saved to: {report_output_path}')

    except Exception as e:
        print(f'Error: {str(e)}')
        sys.exit(1)


if __name__ == '__main__':
    main()
