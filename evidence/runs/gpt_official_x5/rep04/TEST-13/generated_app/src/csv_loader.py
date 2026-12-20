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
                # fallback parse
                timestamp = datetime.strptime(row['timestamp'], '%Y-%m-%d %H:%M:%S')
            transaction = TransactionRecord(
                transaction_id=row['transaction_id'],
                account_id=row['account_id'],
                amount=float(row['amount']),
                currency=row['currency'],
                timestamp=timestamp
            )
            transactions.append(transaction)
    return transactions
