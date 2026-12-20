import csv
from datetime import datetime
from typing import List, Tuple
from src.models import Transaction, ValidationError


class CSVProcessor:
    def __init__(self):
        self.errors = []
    
    def read_csv(self, file_path: str) -> Tuple[List[Transaction], List[ValidationError]]:
        transactions = []
        errors = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                
                for row_num, row in enumerate(reader, start=2):
                    try:
                        transaction = self._parse_row(row)
                        transactions.append(transaction)
                    except Exception as e:
                        error = ValidationError(
                            transaction_id=row.get('transaction_id', f'row_{row_num}'),
                            error_type='parse_error',
                            error_message=str(e),
                            field_name=None
                        )
                        errors.append(error)
        except FileNotFoundError:
            raise FileNotFoundError(f"CSV file not found: {file_path}")
        except Exception as e:
            raise Exception(f"Error reading CSV file: {str(e)}")
        
        return transactions, errors
    
    def _parse_row(self, row: dict) -> Transaction:
        required_fields = ['transaction_id', 'timestamp', 'amount', 'currency', 
                          'account_from', 'account_to', 'description']
        
        for field in required_fields:
            if field not in row or not row[field]:
                raise ValueError(f"Missing required field: {field}")
        
        try:
            timestamp = datetime.fromisoformat(row['timestamp'])
        except ValueError:
            raise ValueError(f"Invalid timestamp format: {row['timestamp']}")
        
        try:
            amount = float(row['amount'])
        except ValueError:
            raise ValueError(f"Invalid amount: {row['amount']}")
        
        return Transaction(
            transaction_id=row['transaction_id'],
            timestamp=timestamp,
            amount=amount,
            currency=row['currency'],
            account_from=row['account_from'],
            account_to=row['account_to'],
            description=row['description']
        )
