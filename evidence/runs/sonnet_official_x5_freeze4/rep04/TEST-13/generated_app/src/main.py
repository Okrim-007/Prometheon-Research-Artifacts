import sys
from src.csv_processor import CSVProcessor
from src.database import Database
from src.validator import TransactionValidator
from src.audit import AuditLogger
from src.report_generator import ReportGenerator


def main():
    if len(sys.argv) < 2:
        print("Usage: python -m src.main <csv_file_path>")
        sys.exit(1)
    
    csv_file_path = sys.argv[1]
    
    print(f"Starting compliance processing for: {csv_file_path}")
    
    database = Database()
    audit_logger = AuditLogger(database)
    csv_processor = CSVProcessor()
    validator = TransactionValidator()
    report_generator = ReportGenerator(database)
    
    try:
        audit_logger.log_csv_processing_start(csv_file_path)
        
        print("Reading CSV file...")
        transactions = csv_processor.read_csv(csv_file_path)
        
        if csv_processor.get_errors():
            print(f"\nWarning: {len(csv_processor.get_errors())} rows could not be parsed:")
            for error in csv_processor.get_errors():
                print(f"  - {error}")
        
        print(f"Successfully parsed {len(transactions)} transactions.")
        audit_logger.log_csv_processing_complete(csv_file_path, len(transactions))
        
        print("\nValidating transactions...")
        audit_logger.log_validation_start(len(transactions))
        
        valid_count = 0
        invalid_count = 0
        
        for transaction in transactions:
            is_valid = validator.validate(transaction)
            
            if is_valid:
                database.insert_transaction(transaction)
                valid_count += 1
            else:
                invalid_count += 1
                for error in validator.get_validation_errors():
                    database.insert_validation_error(error)
        
        print(f"Validation complete: {valid_count} valid, {invalid_count} invalid")
        audit_logger.log_validation_complete(valid_count, invalid_count)
        
        print("\nGenerating compliance report...")
        report = report_generator.generate_report()
        audit_logger.log_report_generation(report.report_id)
        
        report_generator.print_report(report)
        
        print("Processing complete.")
        
    except FileNotFoundError as e:
        error_msg = str(e)
        print(f"Error: {error_msg}")
        audit_logger.log_error("FILE_NOT_FOUND", error_msg)
        sys.exit(1)
    
    except Exception as e:
        error_msg = str(e)
        print(f"Unexpected error: {error_msg}")
        audit_logger.log_error("UNEXPECTED_ERROR", error_msg)
        sys.exit(1)


if __name__ == "__main__":
    main()
