import csv
from datetime import datetime
from pathlib import Path
from typing import Dict, List

from src.validator import validate_transaction
from src.database import store_audit_entry, store_validation_error, store_transaction


def process_csv_file(csv_path: str, db_path: str = "compliance.db") -> Dict[str, int]:
    """Process CSV file containing transactions and validate each entry."""
    stats = {
        "total": 0,
        "valid": 0,
        "invalid": 0
    }
    
    csv_file = Path(csv_path)
    if not csv_file.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")
    
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        required_fields = ['transaction_id', 'timestamp', 'amount', 'currency', 'account_id', 'transaction_type']
        
        for row_num, row in enumerate(reader, start=2):
            stats["total"] += 1
            
            # Check for missing required fields
            missing_fields = [field for field in required_fields if field not in row]
            if missing_fields:
                transaction_id = row.get('transaction_id', f'ROW_{row_num}')
                for field in missing_fields:
                    store_validation_error(transaction_id, field, f"Missing required field: {field}", db_path)
                    store_audit_entry(transaction_id, "VALIDATION_FAILED", f"Missing field: {field}", db_path)
                stats["invalid"] += 1
                continue
            
            transaction_id = row['transaction_id']
            timestamp_str = row['timestamp']
            amount_str = row['amount']
            currency = row['currency']
            account_id = row['account_id']
            transaction_type = row['transaction_type']
            description = row.get('description', '')
            
            # Validate transaction
            validation_result = validate_transaction(
                transaction_id, timestamp_str, amount_str, currency, account_id, transaction_type
            )
            
            if validation_result.is_valid:
                # Store valid transaction
                store_transaction(
                    transaction_id, timestamp_str, float(amount_str), 
                    currency, account_id, transaction_type, description, db_path
                )
                store_audit_entry(transaction_id, "VALIDATED", "Transaction passed all validation checks", db_path)
                stats["valid"] += 1
            else:
                # Store validation errors
                for field_name, error_message in validation_result.errors:
                    store_validation_error(transaction_id, field_name, error_message, db_path)
                store_audit_entry(transaction_id, "VALIDATION_FAILED", 
                                f"{len(validation_result.errors)} validation error(s)", db_path)
                stats["invalid"] += 1
    
    return stats
