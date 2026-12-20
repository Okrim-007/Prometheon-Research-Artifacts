import csv
from datetime import datetime
from typing import List
from src.entities import TransactionRecord

def load_transactions(csv_file_path: str) -> List[TransactionRecord]:
    transactions = []
    with open(csv_file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            try:
                transaction_date = datetime.strptime(row['transaction_date'], '%Y-%m-%d')
                amount = float(row['amount'])
                transaction = TransactionRecord(
                    transaction_id=row['transaction_id'],
                    account_id=row['account_id'],
                    transaction_date=transaction_date,
                    amount=amount,
                    currency=row['currency'],
                    description=row.get('description')
                )
                transactions.append(transaction)
            except Exception as e:
                # Skip malformed rows silently or could log
                continue
    return transactions
