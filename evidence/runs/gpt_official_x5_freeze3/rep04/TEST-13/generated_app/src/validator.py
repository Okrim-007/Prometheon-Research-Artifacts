from datetime import datetime
from src.entities import TransactionRecord

VALID_CURRENCIES = {'USD', 'EUR', 'GBP', 'JPY', 'CHF', 'CAD', 'AUD'}


def validate_transaction(transaction: TransactionRecord) -> None:
    errors = []
    if not transaction.transaction_id:
        errors.append('Missing transaction_id')
    if not transaction.account_id:
        errors.append('Missing account_id')
    if transaction.amount == 0:
        errors.append('Amount cannot be zero')
    if transaction.currency not in VALID_CURRENCIES:
        errors.append(f'Invalid currency: {transaction.currency}')
    if transaction.timestamp > datetime.utcnow():
        errors.append('Timestamp is in the future')

    transaction.validation_errors = errors
    transaction.processed_timestamp = datetime.utcnow()
