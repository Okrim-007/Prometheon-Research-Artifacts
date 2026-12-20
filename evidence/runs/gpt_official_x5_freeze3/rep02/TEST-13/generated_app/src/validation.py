from src.entities import TransactionRecord

def validate_transaction(transaction: TransactionRecord) -> list[str]:
    errors = []
    if not transaction.transaction_id:
        errors.append(f"Transaction missing ID.")
    if transaction.amount == 0:
        errors.append(f"Transaction {transaction.transaction_id} has zero amount.")
    if transaction.currency not in ('USD', 'EUR', 'GBP', 'JPY'):
        errors.append(f"Transaction {transaction.transaction_id} has unsupported currency {transaction.currency}.")
    if transaction.date.year < 2000 or transaction.date.year > 2100:
        errors.append(f"Transaction {transaction.transaction_id} has invalid date {transaction.date}.")
    return errors
