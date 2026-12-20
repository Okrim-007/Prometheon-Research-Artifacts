import csv
from typing import List
from src.models import Transaction, ValidationError
from src.validator import validate_transaction
from src.database import Database, store_transaction, store_validation_error
from src.audit import create_audit_entry


class CSVProcessor:
    """Processes CSV files containing transaction data."""

    def __init__(self, db: Database):
        self.db = db

    def process_csv_file(self, csv_path: str) -> tuple[int, int]:
        """Process CSV file and return counts of valid and invalid transactions."""
        valid_count = 0
        invalid_count = 0

        try:
            with open(csv_path, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)

                for row_num, row in enumerate(reader, start=2):
                    try:
                        # Parse transaction from CSV row
                        transaction = self._parse_transaction(row)

                        # Create audit entry for processing start
                        create_audit_entry(
                            self.db,
                            transaction.transaction_id,
                            "processing_started",
                            f"Row {row_num}"
                        )

                        # Validate transaction
                        errors = validate_transaction(transaction)

                        if errors:
                            # Store validation errors
                            for error in errors:
                                store_validation_error(self.db, error)

                            # Create audit entry for validation failure
                            create_audit_entry(
                                self.db,
                                transaction.transaction_id,
                                "validation_failed",
                                f"{len(errors)} error(s) found"
                            )
                            invalid_count += 1
                        else:
                            # Store valid transaction
                            store_transaction(self.db, transaction)

                            # Create audit entry for successful processing
                            create_audit_entry(
                                self.db,
                                transaction.transaction_id,
                                "processing_completed",
                                "Transaction stored successfully"
                            )
                            valid_count += 1

                    except Exception as e:
                        # Handle malformed rows
                        transaction_id = row.get('transaction_id', f'row_{row_num}')
                        error = ValidationError(
                            transaction_id=transaction_id,
                            field_name="row_parsing",
                            error_message=f"Failed to parse row: {str(e)}",
                            timestamp=self._get_timestamp()
                        )
                        store_validation_error(self.db, error)

                        create_audit_entry(
                            self.db,
                            transaction_id,
                            "parsing_failed",
                            str(e)
                        )
                        invalid_count += 1

        except FileNotFoundError:
            raise FileNotFoundError(f"CSV file not found: {csv_path}")
        except Exception as e:
            raise Exception(f"Error processing CSV file: {str(e)}")

        return valid_count, invalid_count

    def _parse_transaction(self, row: dict) -> Transaction:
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


def process_csv_file(db: Database, csv_path: str) -> tuple[int, int]:
    """Convenience function to process a CSV file."""
    processor = CSVProcessor(db)
    return processor.process_csv_file(csv_path)
