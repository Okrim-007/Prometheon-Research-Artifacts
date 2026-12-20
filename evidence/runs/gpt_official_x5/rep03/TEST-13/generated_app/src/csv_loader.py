import csv
from dataclasses import dataclass
from typing import List, Iterator

@dataclass(frozen=True)
class TransactionRecord:
    transaction_id: str
    date: str
    amount: float
    currency: str
    description: str


def load_transactions(csv_path: str) -> List[TransactionRecord]:
    transactions = []
    with open(csv_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            try:
                amount = float(row['amount'])
            except (ValueError, KeyError):
                amount = 0.0
            tr = TransactionRecord(
                transaction_id=row.get('transaction_id', '').strip(),
                date=row.get('date', '').strip(),
                amount=amount,
                currency=row.get('currency', '').strip(),
                description=row.get('description', '').strip()
            )
            transactions.append(tr)
    return transactions
