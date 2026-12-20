import csv
from typing import List
from src.entities import TransactionRecord

def load_transactions_from_csv(file_path: str) -> List[TransactionRecord]:
    transactions = []
    with open(file_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            try:
                amount = float(row['amount'])
            except (ValueError, KeyError):
                amount = 0.0
            tr = TransactionRecord(
                transaction_id=row.get('transaction_id', '').strip(),
                account_id=row.get('account_id', '').strip(),
                amount=amount,
                currency=row.get('currency', '').strip(),
                timestamp=row.get('timestamp', '').strip(),
                metadata={k: v for k, v in row.items() if k not in {'transaction_id', 'account_id', 'amount', 'currency', 'timestamp'}}
            )
            transactions.append(tr)
    return transactions
