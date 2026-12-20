from datetime import datetime
from src.models import AuditEntry
from src.database import Database


class AuditLogger:
    def __init__(self, database: Database):
        self.database = database

    def log(self, operation: str, details: str, user: str = "system"):
        entry = AuditEntry(
            entry_id=None,
            timestamp=datetime.now(),
            operation=operation,
            details=details,
            user=user
        )
        self.database.insert_audit_entry(entry)

    def log_csv_processing_start(self, file_path: str):
        self.log(
            operation="CSV_PROCESSING_START",
            details=f"Started processing CSV file: {file_path}"
        )

    def log_csv_processing_complete(self, file_path: str, transaction_count: int):
        self.log(
            operation="CSV_PROCESSING_COMPLETE",
            details=f"Completed processing CSV file: {file_path}, transactions: {transaction_count}"
        )

    def log_validation_start(self, transaction_count: int):
        self.log(
            operation="VALIDATION_START",
            details=f"Started validation of {transaction_count} transactions"
        )

    def log_validation_complete(self, valid_count: int, invalid_count: int):
        self.log(
            operation="VALIDATION_COMPLETE",
            details=f"Validation complete: {valid_count} valid, {invalid_count} invalid"
        )

    def log_report_generation(self, report_id: str):
        self.log(
            operation="REPORT_GENERATED",
            details=f"Generated compliance report: {report_id}"
        )

    def log_error(self, error_type: str, error_message: str):
        self.log(
            operation="ERROR",
            details=f"{error_type}: {error_message}"
        )
