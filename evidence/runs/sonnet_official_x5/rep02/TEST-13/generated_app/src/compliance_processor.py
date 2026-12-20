import argparse
import sys
from pathlib import Path
from typing import List, Dict, Any

from src.database import initialize_database
from src.csv_reader import read_transactions
from src.validator import validate_transaction
from src.audit import log_transaction_processing
from src.report_generator import generate_compliance_report


def process_csv_file(csv_file_path: str, output_report_path: str = None) -> Dict[str, Any]:
    if output_report_path is None:
        output_report_path = str(Path(csv_file_path).parent / "compliance_report.json")
    
    initialize_database()
    
    print(f"Reading transactions from {csv_file_path}...")
    transactions = read_transactions(csv_file_path)
    print(f"Found {len(transactions)} transactions")
    
    valid_count = 0
    invalid_count = 0
    
    print("Validating transactions...")
    for transaction in transactions:
        transaction_id = transaction.get('transaction_id', 'unknown')
        is_valid, errors = validate_transaction(transaction)
        
        log_transaction_processing(transaction_id, is_valid, errors)
        
        if is_valid:
            valid_count += 1
        else:
            invalid_count += 1
    
    print(f"Validation complete: {valid_count} valid, {invalid_count} invalid")
    
    print(f"Generating compliance report to {output_report_path}...")
    report = generate_compliance_report(transactions, valid_count, output_report_path)
    
    print(f"Compliance report generated successfully")
    print(f"Total transactions: {report.total_transactions}")
    print(f"Valid: {report.valid_transactions}")
    print(f"Invalid: {report.invalid_transactions}")
    print(f"Total amount: ${report.total_amount:.2f}")
    
    return {
        'total_transactions': report.total_transactions,
        'valid_transactions': report.valid_transactions,
        'invalid_transactions': report.invalid_transactions,
        'total_amount': report.total_amount,
        'report_path': output_report_path
    }


def main():
    parser = argparse.ArgumentParser(
        description='Process CSV transaction file and generate compliance report'
    )
    parser.add_argument(
        'csv_file',
        help='Path to CSV file containing transactions'
    )
    parser.add_argument(
        '-o', '--output',
        dest='output_report',
        help='Path for output compliance report (default: compliance_report.json in same directory as CSV)'
    )
    
    args = parser.parse_args()
    
    try:
        result = process_csv_file(args.csv_file, args.output_report)
        sys.exit(0)
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error processing file: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
