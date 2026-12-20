import csv
from datetime import datetime
from typing import Optional
from src.models import Transaction


class CSVProcessor:
    def __init__(self):
        self.errors = []

    def read_csv(self, file_path: str) -> list[Transaction]:
        transactions = []
        self.errors = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                
                for row_num, row in enumerate(reader, start=2):
                    try:
                        transaction = self._parse_row(row)
                        if transaction:
                            transactions.append(transaction)
                    except Exception as e:
                        error_msg = f"Row {row_num}: {str(e)}"
                        self.errors.append(error_msg)
                        print(f"Error parsing row {row_num}: {e}")
        
        except FileNotFoundError:
            raise FileNotFoundError(f"CSV file not found: {file_path}")
        except Exception as e:
            raise Exception(f"Error reading CSV file: {e}")
        
        return transactions

    def _parse_row(self, row: dict) -> Optional[Transaction]:
        required_fields = ['transaction_id', 'timestamp', 'amount', 'currency', 'account_id', 'transaction_type']
        
        for field in required_fields:
            if field not in row or not row[field].strip():
                raise ValueError(f"Missing or empty required field: {field}")
        
        try:
            timestamp = datetime.fromisoformat(row['timestamp'].strip())
        except ValueError:
            try:
                timestamp = datetime.strptime(row['timestamp'].strip(), '%Y-%m-%d %H:%M:%S')
            except ValueError:
                raise ValueError(f"Invalid timestamp format: {row['timestamp']}")
        
        try:
            amount = float(row['amount'].strip())
        except ValueError:
            raise ValueError(f"Invalid amount: {row['amount']}")
        
        return Transaction(
            transaction_id=row['transaction_id'].strip(),
            timestamp=timestamp,
            amount=amount,
            currency=row['currency'].strip(),
            account_id=row['account_id'].strip(),
            transaction_type=row['transaction_type'].strip(),
            description=row.get('description', '').strip() or None
        )

    def get_errors(self) -> list[str]:
        return self.errors
