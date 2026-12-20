import csv
from pathlib import Path
from typing import List, Dict, Any


def parse_transaction_row(row: Dict[str, str], row_number: int) -> Dict[str, Any]:
    transaction = {
        'transaction_id': row.get('transaction_id', f'row_{row_number}'),
        'date': row.get('date', ''),
        'amount': row.get('amount', ''),
        'account': row.get('account', ''),
        'description': row.get('description', ''),
        'category': row.get('category', '')
    }
    return transaction


def read_transactions(csv_file_path: str) -> List[Dict[str, Any]]:
    transactions = []
    csv_path = Path(csv_file_path)
    
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_file_path}")
    
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row_number, row in enumerate(reader, start=1):
            try:
                transaction = parse_transaction_row(row, row_number)
                transactions.append(transaction)
            except Exception as e:
                print(f"Warning: Failed to parse row {row_number}: {e}")
                continue
    
    return transactions
