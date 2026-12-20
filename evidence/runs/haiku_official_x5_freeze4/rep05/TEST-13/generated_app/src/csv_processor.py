import csv
from pathlib import Path
from typing import List, Dict

def read_csv_file(file_path: str) -> List[Dict[str, str]]:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f'CSV file not found: {file_path}')
    
    transactions = []
    with open(path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError('CSV file is empty or has no headers')
        for row in reader:
            transactions.append(row)
    
    return transactions

def parse_transaction_row(row: Dict[str, str]) -> Dict[str, str]:
    return {
        'account_id': row.get('account_id', '').strip(),
        'amount': row.get('amount', '').strip(),
        'transaction_date': row.get('transaction_date', '').strip(),
        'description': row.get('description', '').strip()
    }
