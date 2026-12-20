import argparse
import sys
from pathlib import Path

from src.database import init_database
from src.processor import process_csv_file
from src.reporter import generate_compliance_report


def main():
    """CLI entry point for CSV transaction processing and compliance reporting."""
    parser = argparse.ArgumentParser(
        description="Process CSV transactions and generate compliance reports"
    )
    parser.add_argument(
        "csv_file",
        nargs="?",
        help="Path to CSV file containing transactions"
    )
    parser.add_argument(
        "--db",
        default="compliance.db",
        help="Path to SQLite database file (default: compliance.db)"
    )
    parser.add_argument(
        "--report-only",
        action="store_true",
        help="Generate report from existing database without processing new CSV"
    )
    parser.add_argument(
        "--output",
        help="Path to output report file (default: print to stdout)"
    )
    
    args = parser.parse_args()
    
    # Initialize database
    init_database(args.db)
    
    # Process CSV if provided and not in report-only mode
    if not args.report_only:
        if not args.csv_file:
            parser.error("csv_file is required unless --report-only is specified")
        
        print(f"Processing CSV file: {args.csv_file}")
        try:
            stats = process_csv_file(args.csv_file, args.db)
            print(f"\nProcessing complete:")
            print(f"  Total transactions: {stats['total']}")
            print(f"  Valid transactions: {stats['valid']}")
            print(f"  Invalid transactions: {stats['invalid']}")
            print()
        except FileNotFoundError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"Error processing CSV: {e}", file=sys.stderr)
            sys.exit(1)
    
    # Generate compliance report
    print("Generating compliance report...")
    report = generate_compliance_report(args.db)
    
    if args.output:
        output_path = Path(args.output)
        output_path.write_text(report, encoding='utf-8')
        print(f"Report written to: {args.output}")
    else:
        print("\n" + report)
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
