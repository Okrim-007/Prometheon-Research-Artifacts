import csv
from datetime import datetime
from typing import List
from src.entities import TransactionRecord

def load_transactions_from_csv(file_path: str) -> List[TransactionRecord]:
    transactions = []
    with open(file_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            try:
                timestamp = datetime.fromisoformat(row['timestamp'])
            except Exception:
                timestamp = None
            try:
                amount = float(row['amount'])
            except Exception:
                amount = 0.0
            tr = TransactionRecord(
                transaction_id=row.get('transaction_id', '').strip(),
                account_id=row.get('account_id', '').strip(),
                amount=amount,
                currency=row.get('currency', '').strip(),
                timestamp=timestamp
            )
            transactions.append(tr)
    return transactions