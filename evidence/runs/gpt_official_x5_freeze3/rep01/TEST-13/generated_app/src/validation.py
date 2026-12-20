from typing import List, Tuple
from src.entities import TransactionRecord

def validate_transaction(transaction: TransactionRecord) -> Tuple[bool, List[str]]:
    errors = []
    if not transaction.transaction_id:
        errors.append('Missing transaction_id')
    if transaction.amount == 0:
        errors.append('Amount cannot be zero')
    if not transaction.currency:
        errors.append('Missing currency')
    if transaction.date.year < 2000 or transaction.date.year > 2100:
        errors.append('Date out of valid range')
    is_valid = len(errors) == 0
    return is_valid, errors
