import sys
from src.csv_processor import CSVProcessor
from src.validator import TransactionValidator
from src.database import Database
from src.audit import AuditLogger
from src.report_generator import ReportGenerator


def main():
    if len(sys.argv) < 2:
        print('Usage: python -m src.main <csv_file_path>')
        sys.exit(1)
    
    csv_file_path = sys.argv[1]
    
    # Initialize components
    database = Database('transactions.db')
    audit_logger = AuditLogger(database)
    csv_processor = CSVProcessor()
    validator = TransactionValidator()
    report_generator = ReportGenerator(database)
    
    print(f'Processing CSV file: {csv_file_path}')
    audit_logger.log_csv_processing_start(csv_file_path)
    
    # Read CSV
    try:
        transactions, parse_errors = csv_processor.read_csv(csv_file_path)
        print(f'Read {len(transactions)} transactions from CSV')
        
        if parse_errors:
            print(f'Found {len(parse_errors)} parse errors')
            for error in parse_errors:
                database.insert_validation_error(error)
        
        audit_logger.log_csv_processing_complete(csv_file_path, len(transactions))
    except Exception as e:
        print(f'Error reading CSV: {e}')
        audit_logger.log('csv_processing_error', str(e))
        sys.exit(1)
    
    # Validate transactions
    print('Validating transactions...')
    audit_logger.log_validation_start(len(transactions))
    
    validation_errors = validator.validate_batch(transactions)
    
    # Determine which transactions are valid
    invalid_transaction_ids = set(error.transaction_id for error in validation_errors)
    valid_count = len(transactions) - len(invalid_transaction_ids)
    invalid_count = len(invalid_transaction_ids)
    
    print(f'Validation complete: {valid_count} valid, {invalid_count} invalid')
    audit_logger.log_validation_complete(valid_count, invalid_count)
    
    # Store transactions and errors
    print('Storing transactions in database...')
    for transaction in transactions:
        is_valid = transaction.transaction_id not in invalid_transaction_ids
        database.insert_transaction(transaction, is_valid)
        audit_logger.log_transaction_stored(transaction.transaction_id, is_valid)
    
    for error in validation_errors:
        database.insert_validation_error(error)
    
    # Generate report
    print('Generating compliance report...')
    report = report_generator.generate_report()
    report_text = report_generator.format_report(report)
    audit_logger.log_report_generated()
    
    print('\n' + report_text)
    
    # Save report to file
    report_filename = 'compliance_report.txt'
    with open(report_filename, 'w') as f:
        f.write(report_text)
    print(f'\nReport saved to {report_filename}')
    
    print('\nProcessing complete.')


if __name__ == '__main__':
    main()
