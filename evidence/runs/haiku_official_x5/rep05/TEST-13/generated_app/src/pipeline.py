from datetime import datetime
from src.csv_processor import process_csv_input
from src.validator import validate_transaction
from src.database import insert_transaction, insert_validation_error
from src.audit import record_transaction_receipt, record_validation_checkpoint
from src.compliance import generate_compliance_report

def run_pipeline(csv_file_path, conn, output_report_path=None):
    transactions = process_csv_input(csv_file_path)
    process_transactions(conn, transactions)
    report_id = generate_compliance_report(conn, output_report_path)
    return report_id

def process_transactions(conn, transactions):
    for transaction in transactions:
        validate_and_store(conn, transaction)

def validate_and_store(conn, transaction):
    transaction_id = insert_transaction(
        conn,
        transaction.account_number,
        transaction.amount,
        transaction.transaction_date,
        transaction.description,
        transaction.processing_timestamp
    )
    record_transaction_receipt(conn, transaction_id, transaction.account_number)
    
    errors = validate_transaction(transaction)
    if errors:
        for error_type, field_name, error_message in errors:
            insert_validation_error(
                conn,
                transaction_id,
                error_type,
                field_name,
                error_message,
                datetime.now()
            )
        record_validation_checkpoint(conn, transaction_id, 'FAILED')
    else:
        record_validation_checkpoint(conn, transaction_id, 'PASSED')

def generate_report(conn, output_path=None):
    return generate_compliance_report(conn, output_path)
