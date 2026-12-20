from typing import Tuple, List
from src.entities import TransactionRecord

VALID_CURRENCIES = {"USD", "EUR", "GBP", "JPY", "CHF"}


def validate_transaction(transaction: TransactionRecord) -> Tuple[bool, List[str]]:
    errors = []
    if not transaction.transaction_id:
        errors.append("Missing transaction_id")
    if not transaction.account_id:
        errors.append("Missing account_id")
    if transaction.amount == 0:
        errors.append("Amount cannot be zero")
    if transaction.currency not in VALID_CURRENCIES:
        errors.append(f"Unsupported currency: {transaction.currency}")
    # Timestamp format assumed validated on load
    is_valid = len(errors) == 0
    return is_valid, errors
