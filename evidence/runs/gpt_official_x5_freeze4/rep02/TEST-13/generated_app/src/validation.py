from typing import List, Tuple
from src.entities import TransactionRecord

def validate_transaction(transaction: TransactionRecord) -> List[str]:
    errors = []
    if not transaction.transaction_id:
        errors.append(f"Transaction missing transaction_id.")
    if not transaction.account_id:
        errors.append(f"Transaction {transaction.transaction_id} missing account_id.")
    if transaction.amount == 0:
        errors.append(f"Transaction {transaction.transaction_id} has zero amount.")
    if not transaction.currency or len(transaction.currency) != 3:
        errors.append(f"Transaction {transaction.transaction_id} has invalid currency code.")
    return errors
