from datetime import datetime
from src.csv_processor import process_csv_input
from src.validator import validate_transaction
from src.database import insert_transaction, insert_validation_error, get_connection
from src.audit import record_transaction_receipt, record_validation_checkpoint
from src.compliance import generate_compliance_report

def run_pipeline(csv_file_path, output_report_path=None):
    conn = get_connection()
    try:
        transactions = process_transactions(csv_file_path)
        validate_and_store(conn, transactions)
        report_id = generate_report(conn, output_report_path)
        return report_id
    finally:
        conn.close()

def process_transactions(csv_file_path):
    return process_csv_input(csv_file_path)

def validate_and_store(conn, transactions):
    for transaction in transactions:
        tx_id = insert_transaction(
            conn,
            transaction.account_number,
            transaction.amount,
            transaction.transaction_date,
            transaction.description,
            transaction.processing_timestamp
        )
        record_transaction_receipt(conn, tx_id, transaction.account_number)
        
        errors = validate_transaction(transaction)
        if errors:
            for error in errors:
                insert_validation_error(
                    conn,
                    tx_id,
                    error['error_type'],
                    error['field_name'],
                    error['error_message'],
                    datetime.now()
                )
            record_validation_checkpoint(conn, tx_id, 'FAILED')
        else:
            record_validation_checkpoint(conn, tx_id, 'PASSED')

def generate_report(conn, output_path=None):
    return generate_compliance_report(conn, output_path)
