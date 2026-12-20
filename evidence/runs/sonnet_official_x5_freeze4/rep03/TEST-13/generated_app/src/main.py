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
        
    # Initialize database
    db_path = "compliance.db"
    print(f"Initializing database: {db_path}")
    init_database(db_path)
    
    # Process CSV file
    print(f"Processing CSV file: {input_csv_path}")
    with Database(db_path) as db:
        try:
            valid_count, invalid_count = process_csv_file(input_csv_path, db)
            print(f"Processing complete: {valid_count} valid, {invalid_count} invalid transactions")
            
            # Generate compliance report
            print(f"Generating compliance report...")
            generator = ReportGenerator(db)
            report = generator.generate()
            formatted_report = generator.format_report(report)
            
            # Write report to file
            with open(output_report_path, 'w', encoding='utf-8') as f:
                f.write(formatted_report)
            print(f"Report written to: {output_report_path}")
            
        except Exception as e:
            print(f"Error during processing: {str(e)}")
            sys.exit(1)
            
    print("Processing completed successfully.")


if __name__ == "__main__":
    main()
