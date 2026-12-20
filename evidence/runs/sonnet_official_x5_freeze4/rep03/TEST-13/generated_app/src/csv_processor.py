import csv
from typing import List
from src.models import Transaction, ValidationError
from src.validator import validate_transaction
from src.database import Database, store_transaction, store_validation_error
from src.audit import AuditLogger


class CSVProcessor:
    def __init__(self, db: Database):
        self.db = db
        self.audit_logger = AuditLogger(db)
        
    def process_file(self, csv_path: str) -> tuple[int, int]:
        """Process CSV file and return counts of valid and invalid transactions."""
        valid_count = 0
        invalid_count = 0
        
        try:
            with open(csv_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                
                for row_num, row in enumerate(reader, start=2):
                    try:
                        transaction = self._parse_row(row)
                        is_valid, errors = validate_transaction(transaction)
                        
                        if is_valid:
                            store_transaction(self.db, transaction)
                            self.audit_logger.log(
                                transaction.transaction_id,
                                'VALIDATED',
                                f'Transaction validated and stored successfully'
                            )
                            valid_count += 1
                        else:
                            for error in errors:
                                store_validation_error(self.db, error)
                            self.audit_logger.log(
                                transaction.transaction_id,
                                'VALIDATION_FAILED',
                                f'Transaction failed validation with {len(errors)} error(s)'
                            )
                            invalid_count += 1
                            
                    except Exception as e:
                        # Handle malformed rows
                        transaction_id = row.get('transaction_id', f'ROW_{row_num}')
                        error = ValidationError(
                            transaction_id=transaction_id,
                            field_name='row_parsing',
                            error_message=f'Failed to parse row: {str(e)}',
                            timestamp=self._get_timestamp()
                        )
                        store_validation_error(self.db, error)
                        self.audit_logger.log(
                            transaction_id,
                            'PARSE_ERROR',
                            f'Row parsing failed: {str(e)}'
                        )
                        invalid_count += 1
                        
        except FileNotFoundError:
            raise FileNotFoundError(f"CSV file not found: {csv_path}")
        except Exception as e:
            raise Exception(f"Error processing CSV file: {str(e)}")
            
        return valid_count, invalid_count
        
    def _parse_row(self, row: dict) -> Transaction:
        """Parse a CSV row into a Transaction object."""
        return Transaction(
            transaction_id=row.get('transaction_id', '').strip(),
            timestamp=row.get('timestamp', '').strip(),
            amount=float(row.get('amount', 0)),
            currency=row.get('currency', '').strip(),
            sender=row.get('sender', '').strip(),
            receiver=row.get('receiver', '').strip(),
            transaction_type=row.get('transaction_type', '').strip(),
            status=row.get('status', '').strip()
        )
        
    def _get_timestamp(self) -> str:
        """Get current timestamp."""
        from src.timestamp_util import get_current_timestamp
        return get_current_timestamp()


def process_csv_file(csv_path: str, db: Database) -> tuple[int, int]:
    """Process a CSV file and return counts of valid and invalid transactions."""
    processor = CSVProcessor(db)
    return processor.process_file(csv_path)
