from typing import Tuple, List
from src.entities import TransactionRecord

class ValidationError:
    def __init__(self, transaction_id: str, message: str):
        self.transaction_id = transaction_id
        self.message = message

    def __str__(self):
        return f"Transaction {self.transaction_id}: {self.message}"

def validate_transaction(transaction: TransactionRecord) -> Tuple[bool, List[str]]:
    errors = []
    if not transaction.transaction_id:
        errors.append("Missing transaction_id")
    if not transaction.account_id:
        errors.append("Missing account_id")
    if transaction.amount == 0:
        errors.append("Amount cannot be zero")
    if transaction.currency not in {"USD", "EUR", "GBP", "JPY", "CHF"}:
        errors.append(f"Unsupported currency: {transaction.currency}")
    if transaction.timestamp > transaction.timestamp.now():
        errors.append("Timestamp cannot be in the future")
    is_valid = len(errors) == 0
    return is_valid, errors
