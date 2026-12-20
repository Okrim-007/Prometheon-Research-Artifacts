from datetime import datetime
from src.entities import TransactionRecord

def validate_transaction(transaction: TransactionRecord) -> None:
    errors = []
    if not transaction.transaction_id:
        errors.append('Missing transaction_id')
    if not transaction.account_id:
        errors.append('Missing account_id')
    if transaction.amount == 0.0:
        errors.append('Amount is zero or invalid')
    if not transaction.currency:
        errors.append('Missing currency')
    if not transaction.timestamp:
        errors.append('Invalid or missing timestamp')
    transaction.validation_errors = errors
    transaction.processed_timestamp = datetime.utcnow()