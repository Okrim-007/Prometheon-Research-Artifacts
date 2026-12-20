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
                amount = float(row['amount'])
                tr = TransactionRecord(
                    transaction_id=row['transaction_id'],
                    account_id=row['account_id'],
                    amount=amount,
                    currency=row['currency'],
                    timestamp=timestamp,
                    description=row.get('description') or None
                )
                transactions.append(tr)
            except Exception as e:
                # Skip malformed rows deterministically
                continue
    return transactions
