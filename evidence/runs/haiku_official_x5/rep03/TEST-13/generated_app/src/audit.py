from datetime import datetime
from src.models import AuditTrail
from src.database import insert_audit_entry

def record_transaction_receipt(conn, transaction_id, account_number):
    timestamp = datetime.now()
    details = f'Transaction received for account {account_number}'
    insert_audit_entry(conn, 'TRANSACTION_RECEIPT', details, timestamp, transaction_id)

def record_validation_checkpoint(conn, transaction_id, validation_status):
    timestamp = datetime.now()
    details = f'Validation checkpoint: {validation_status}'
    insert_audit_entry(conn, 'VALIDATION_CHECKPOINT', details, timestamp, transaction_id)

def record_report_generation(conn, report_id):
    timestamp = datetime.now()
    details = f'Compliance report generated with ID {report_id}'
    insert_audit_entry(conn, 'REPORT_GENERATION', details, timestamp)

def create_audit_entry(conn, action, details, transaction_id=None):
    timestamp = datetime.now()
    insert_audit_entry(conn, action, details, timestamp, transaction_id)
