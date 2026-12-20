from datetime import datetime
from typing import Optional
from src.models import AuditEntry
from src.database import Database


class AuditLogger:
    def __init__(self, database: Database):
        self.database = database
    
    def log(self, operation: str, details: str, transaction_id: Optional[str] = None) -> int:
        entry = AuditEntry(
            entry_id=None,
            timestamp=datetime.now(),
            operation=operation,
            details=details,
            transaction_id=transaction_id
        )
        return self.database.insert_audit_entry(entry)
    
    def log_csv_processing_start(self, file_path: str) -> int:
        return self.log('csv_processing_start', f'Started processing CSV file: {file_path}')
    
    def log_csv_processing_complete(self, file_path: str, transaction_count: int) -> int:
        return self.log('csv_processing_complete', f'Completed processing {transaction_count} transactions from {file_path}')
    
    def log_validation_start(self, transaction_count: int) -> int:
        return self.log('validation_start', f'Started validation of {transaction_count} transactions')
    
    def log_validation_complete(self, valid_count: int, invalid_count: int) -> int:
        return self.log('validation_complete', f'Validation complete: {valid_count} valid, {invalid_count} invalid')
    
    def log_transaction_stored(self, transaction_id: str, is_valid: bool) -> int:
        status = 'valid' if is_valid else 'invalid'
        return self.log('transaction_stored', f'Transaction stored as {status}', transaction_id)
    
    def log_report_generated(self) -> int:
        return self.log('report_generated', 'Compliance report generated')
