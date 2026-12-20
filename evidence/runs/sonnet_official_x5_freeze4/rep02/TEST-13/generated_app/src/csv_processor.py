import csv
from typing import List, Tuple
from src.models import Transaction, ValidationError
from datetime import datetime


class CSVProcessor:
    def __init__(self):
        pass


def read_csv_file(file_path: str) -> Tuple[List[Transaction], List[ValidationError]]:
    transactions = []
    errors = []

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row_num, row in enumerate(reader, start=2):
                try:
                    transaction = parse_transaction_row(row)
                    transactions.append(transaction)
                except Exception as e:
                    error = ValidationError(
                        transaction_id=row.get('transaction_id', f'row_{row_num}'),
                        field_name='csv_parse',
                        error_message=str(e),
                        timestamp=datetime.now().isoformat()
                    )
                    errors.append(error)
    except FileNotFoundError:
        error = ValidationError(
            transaction_id='file_error',
            field_name='file_path',
            error_message=f'File not found: {file_path}',
            timestamp=datetime.now().isoformat()
        )
        errors.append(error)
    except Exception as e:
        error = ValidationError(
            transaction_id='file_error',
            field_name='file_read',
            error_message=str(e),
            timestamp=datetime.now().isoformat()
        )
        errors.append(error)

    return transactions, errors


def parse_transaction_row(row: dict) -> Transaction:
    required_fields = ['transaction_id', 'timestamp', 'amount', 'currency', 'account_id', 'transaction_type']
    
    for field in required_fields:
        if field not in row or not row[field]:
            raise ValueError(f"Missing required field: {field}")

    return Transaction(
        transaction_id=row['transaction_id'].strip(),
        timestamp=row['timestamp'].strip(),
        amount=float(row['amount']),
        currency=row['currency'].strip(),
        account_id=row['account_id'].strip(),
        transaction_type=row['transaction_type'].strip(),
        description=row.get('description', '').strip() if row.get('description') else None
    )
