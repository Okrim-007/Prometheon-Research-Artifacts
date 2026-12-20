import csv
from datetime import datetime
from typing import List
from src.entities import TransactionRecord

def load_transactions_from_csv(csv_file_path: str) -> List[TransactionRecord]:
    transactions = []
    with open(csv_file_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            # Parse and create TransactionRecord
            # Expecting fields: transaction_id, account_id, amount, currency, timestamp
            try:
                amount = float(row['amount'])
                timestamp = row['timestamp']
                # Validate timestamp format by parsing
                datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
                tr = TransactionRecord(
                    transaction_id=row['transaction_id'],
                    account_id=row['account_id'],
                    amount=amount,
                    currency=row['currency'],
                    timestamp=timestamp
                )
                transactions.append(tr)
            except Exception:
                # Skip malformed rows silently
                continue
    return transactions
