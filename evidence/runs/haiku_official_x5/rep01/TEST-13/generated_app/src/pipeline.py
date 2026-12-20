import time
from datetime import datetime
from pathlib import Path
from src.csv_processor import read_csv_file, parse_transaction_row
from src.validator import validate_transaction
from src.database import insert_transaction, insert_validation_error, insert_audit_entry, insert_compliance_report
from src.audit_trail import create_audit_entry
from src.report_generator import generate_compliance_report, write_report_to_file

def run_processing_pipeline(input_csv_path: str, output_report_path: str) -> None:
    start_time = time.time()
    
    try:
        transactions = read_csv_file(input_csv_path)
    except Exception as e:
        print(f'Error reading CSV file: {e}')
        return
    
    total_records = len(transactions)
    valid_records = 0
    invalid_records = 0
    validation_errors_list = []
    
    for row_number, row in enumerate(transactions, start=1):
        parsed_row = parse_transaction_row(row)
        validation_result = validate_transaction(parsed_row, row_number)
        
        if validation_result.is_valid:
            valid_records += 1
            try:
                insert_transaction(
                    account_id=parsed_row['account_id'],
                    amount=float(parsed_row['amount']),
                    transaction_date=parsed_row['transaction_date'],
                    description=parsed_row['description'] if parsed_row['description'] else None
                )
            except Exception as e:
                invalid_records += 1
                print(f'Error inserting transaction at row {row_number}: {e}')
        else:
            invalid_records += 1
            for error in validation_result.errors:
                insert_validation_error(
                    transaction_row=row_number,
                    error_type=error.error_type,
                    error_message=error.error_message,
                    severity=error.severity
                )
                validation_errors_list.append({
                    'row': row_number,
                    'error_type': error.error_type,
                    'error_message': error.error_message,
                    'severity': error.severity
                })
    
    end_time = time.time()
    processing_duration_ms = int((end_time - start_time) * 1000)
    
    audit_entry_id = insert_audit_entry(
        event_type='CSV_PROCESSING',
        record_count=total_records,
        error_count=invalid_records,
        processing_duration_ms=processing_duration_ms,
        details=f'Processed {total_records} records from {input_csv_path}'
    )
    
    report_content = generate_compliance_report(
        total_records=total_records,
        valid_records=valid_records,
        invalid_records=invalid_records,
        validation_errors=validation_errors_list,
        audit_entry_id=audit_entry_id
    )
    
    write_report_to_file(report_content, output_report_path)
    
    insert_compliance_report(
        report_path=output_report_path,
        total_records=total_records,
        valid_records=valid_records,
        invalid_records=invalid_records,
        audit_entry_id=audit_entry_id
    )
    
    print(f'Processing complete. Report written to {output_report_path}')
    print(f'Total: {total_records}, Valid: {valid_records}, Invalid: {invalid_records}')
    print(f'Processing duration: {processing_duration_ms}ms')
