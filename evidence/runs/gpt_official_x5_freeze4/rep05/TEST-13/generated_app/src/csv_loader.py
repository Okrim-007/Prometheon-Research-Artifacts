import csv
from datetime import datetime
from typing import List
from src.entities import TransactionRecord

def load_transactions(csv_file_path: str) -> List[TransactionRecord]:
    transactions = []
    with open(csv_file_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            try:
                transaction = TransactionRecord(
                    transaction_id=row['transaction_id'],
                    account_id=row['account_id'],
                    date=datetime.strptime(row['date'], '%Y-%m-%d'),
                    amount=float(row['amount']),
                    currency=row['currency'],
                    description=row.get('description', '')
                )
                transactions.append(transaction)
            except Exception as e:
                # Skip or log malformed rows silently here
                # For deterministic behavior, we skip silently
                continue
    return transactions
