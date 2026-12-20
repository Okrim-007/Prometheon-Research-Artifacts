import sys
import os
from src.database import Database, init_database
from src.csv_processor import process_csv_file
from src.report_generator import ReportGenerator


def main():
    """Main entry point for the compliance processing application."""
    if len(sys.argv) < 3:
        print("Usage: python -m src.main <input_csv_path> <output_report_path>")
        print("Example: python -m src.main transactions.csv report.txt")
        sys.exit(1)

    input_csv_path = sys.argv[1]
    output_report_path = sys.argv[2]

    # Validate input file exists
    if not os.path.exists(input_csv_path):
        print(f"Error: Input file not found: {input_csv_path}")
        sys.exit(1)

    print("Initializing database...")
    init_database()

    print(f"Processing CSV file: {input_csv_path}")
    with Database() as db:
        try:
            valid_count, invalid_count = process_csv_file(db, input_csv_path)
            print(f"Processing complete: {valid_count} valid, {invalid_count} invalid transactions")

            print("Generating compliance report...")
            generator = ReportGenerator(db)
            report = generator.generate_compliance_report()
            formatted_report = generator.format_report(report)

            # Write report to file
            with open(output_report_path, 'w', encoding='utf-8') as f:
                f.write(formatted_report)

            print(f"Report generated: {output_report_path}")
            print("\nReport Summary:")
            print(f"  Total Transactions: {report.total_transactions}")
            print(f"  Valid: {report.valid_transactions}")
            print(f"  Invalid: {report.invalid_transactions}")
            print(f"  Total Amount: ${report.total_amount:,.2f}")

        except Exception as e:
            print(f"Error: {str(e)}")
            sys.exit(1)


if __name__ == "__main__":
    main()
