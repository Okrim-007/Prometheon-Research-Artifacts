from typing import Tuple, List
from src.entities import TransactionRecord
import re

def validate_transaction(transaction: TransactionRecord) -> Tuple[bool, List[str]]:
    errors = []
    if not transaction.transaction_id:
        errors.append(f"Transaction missing transaction_id.")
    if not transaction.account_id:
        errors.append(f"Transaction {transaction.transaction_id} missing account_id.")
    if transaction.amount == 0.0:
        errors.append(f"Transaction {transaction.transaction_id} has zero or invalid amount.")
    if not transaction.currency or not re.match(r'^[A-Z]{3}$', transaction.currency):
        errors.append(f"Transaction {transaction.transaction_id} has invalid currency code.")
    if not transaction.timestamp:
        errors.append(f"Transaction {transaction.transaction_id} missing timestamp.")
    # Additional validations can be added here
    return (len(errors) == 0, errors)
