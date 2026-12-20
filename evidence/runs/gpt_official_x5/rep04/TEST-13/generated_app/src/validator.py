from src.entities import TransactionRecord
from typing import List

VALID_CURRENCIES = {'USD', 'EUR', 'GBP', 'JPY', 'CHF', 'CAD', 'AUD'}


def validate_transaction(transaction: TransactionRecord) -> None:
    errors: List[str] = []
    if not transaction.transaction_id:
        errors.append('Missing transaction_id')
    if not transaction.account_id:
        errors.append('Missing account_id')
    if transaction.amount == 0:
        errors.append('Amount cannot be zero')
    if transaction.currency not in VALID_CURRENCIES:
        errors.append(f'Invalid currency: {transaction.currency}')
    if transaction.timestamp is None:
        errors.append('Missing or invalid timestamp')
    transaction.validation_errors.extend(errors)
