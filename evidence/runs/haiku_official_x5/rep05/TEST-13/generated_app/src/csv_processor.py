import csv
from pathlib import Path
from src.models import Transaction
from datetime import datetime

def read_csv_file(file_path):
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f'CSV file not found: {file_path}')
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def parse_csv_rows(csv_content):
    lines = csv_content.strip().split('\n')
    if not lines:
        return []
    reader = csv.DictReader(lines)
    rows = list(reader)
    return rows

def process_csv_input(file_path):
    csv_content = read_csv_file(file_path)
    rows = parse_csv_rows(csv_content)
    transactions = []
    for row in rows:
        try:
            transaction = Transaction(
                account_number=row.get('account_number', '').strip(),
                amount=float(row.get('amount', 0)) if row.get('amount') else None,
                transaction_date=row.get('transaction_date', '').strip(),
                description=row.get('description', '').strip(),
                processing_timestamp=datetime.now()
            )
            transactions.append(transaction)
        except (ValueError, KeyError) as e:
            continue
    return transactions
