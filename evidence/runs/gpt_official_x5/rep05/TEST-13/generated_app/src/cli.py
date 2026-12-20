import argparse
import sys
from src.processor import process_csv_file

def main() -> None:
    parser = argparse.ArgumentParser(description="Process a CSV file of transactions and generate a compliance report.")
    parser.add_argument('csv_file', help='Path to the input CSV file containing transactions')
    parser.add_argument('--report-file', required=True, help='Path to output the compliance report JSON file')
    parser.add_argument('--audit-db', required=False, help='Optional path to SQLite DB file for audit trail persistence')

    args = parser.parse_args()

    try:
        process_csv_file(args.csv_file, args.report_file, args.audit_db)
        print(f"Compliance report generated at {args.report_file}")
    except Exception as e:
        print(f"Error during processing: {e}", file=sys.stderr)
        sys.exit(1)
