from typing import Tuple, Optional
from src.entities import TransactionRecord

def validate_transaction(transaction: TransactionRecord) -> Tuple[bool, Optional[str]]:
    if not transaction.transaction_id:
        return False, 'Missing transaction_id'
    if not transaction.account_id:
        return False, 'Missing account_id'
    if transaction.amount == 0:
        return False, 'Transaction amount cannot be zero'
    if transaction.currency not in ('USD', 'EUR', 'GBP', 'JPY', 'CHF'):
        return False, f'Unsupported currency: {transaction.currency}'
    if transaction.date.year < 2000 or transaction.date.year > 2100:
        return False, 'Transaction date out of valid range'
    return True, None
