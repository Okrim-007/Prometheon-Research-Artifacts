import argparse
import sys
from pathlib import Path

from database import (
    init_database,
    store_transaction,
    store_validation_error,
    store_audit_entry,
    get_all_audit_entries,
    get_all_validation_errors
)
from validator import validate_transaction
from csv_processor import process_csv_file
from report_generator import generate_compliance_report


def main():
    """Main entry point for CSV transaction processing application."""
    parser = argparse.ArgumentParser(
        description='Process CSV transactions with validation and compliance reporting'
    )
    parser.add_argument(
        'input_csv',
        help='Path to input CSV file containing transactions'
    )
    parser.add_argument(
        '--output-report',
        default='compliance_report.txt',
        help='Path for output compliance report (default: compliance_report.txt)'
    )
    parser.add_argument(
        '--database',
        default='transactions.db',
        help='Path to SQLite database file (default: transactions.db)'
    )
    
    args = parser.parse_args()
    
    try:
        # Initialize database
        print(f"Initializing database: {args.database}")
        db_path = init_database(args.database)
        
        # Process CSV file
        print(f"Processing CSV file: {args.input_csv}")
        transactions = process_csv_file(args.input_csv)
        print(f"Found {len(transactions)} transaction records")
        
        # Validate and store transactions
        valid_count = 0
        error_count = 0
        
        for transaction in transactions:
            row_number = transaction.pop('_row_number', 0)
            validation_result = validate_transaction(transaction, row_number)
            
            if validation_result.is_valid:
                # Store valid transaction
                store_transaction(db_path, transaction)
                store_audit_entry(
                    db_path,
                    transaction['transaction_id'],
                    'PROCESSED',
                    f'Transaction validated and stored from row {row_number}'
                )
                valid_count += 1
            else:
                # Store validation errors
                for error in validation_result.errors:
                    store_validation_error(
                        db_path,
                        row_number,
                        error['field_name'],
                        error['message'],
                        error.get('raw_value')
                    )
                    error_count += 1
                
                # Store audit entry for failed validation
                transaction_id = transaction.get('transaction_id', f'UNKNOWN_ROW_{row_number}')
                store_audit_entry(
                    db_path,
                    transaction_id,
                    'VALIDATION_FAILED',
                    f'Row {row_number} failed validation with {len(validation_result.errors)} error(s)'
                )
        
        print(f"Validation complete: {valid_count} valid, {error_count} errors")
        
        # Generate compliance report
        print(f"Generating compliance report: {args.output_report}")
        audit_entries = get_all_audit_entries(db_path)
        validation_errors = get_all_validation_errors(db_path)
        
        report_path = generate_compliance_report(
            db_path,
            args.output_report,
            audit_entries,
            validation_errors
        )
        
        print(f"Report generated successfully: {report_path}")
        print("Processing complete.")
        
        return 0
    
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
