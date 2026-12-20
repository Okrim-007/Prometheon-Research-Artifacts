from datetime import datetime
from dataclasses import dataclass
from typing import List, Optional
import re


@dataclass
class ValidationResult:
    is_valid: bool
    errors: List[tuple]  # List of (field_name, error_message)


def validate_transaction(transaction_id: str, timestamp_str: str, amount_str: str, 
                        currency: str, account_id: str, transaction_type: str) -> ValidationResult:
    """Validate transaction fields according to business rules."""
    errors = []
    
    # Validate transaction_id
    if not transaction_id or not transaction_id.strip():
        errors.append(("transaction_id", "Transaction ID cannot be empty"))
    elif not re.match(r'^[A-Z0-9-]+$', transaction_id):
        errors.append(("transaction_id", "Transaction ID must contain only uppercase letters, numbers, and hyphens"))
    
    # Validate timestamp
    try:
        datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
    except (ValueError, AttributeError):
        errors.append(("timestamp", "Invalid timestamp format, expected ISO 8601"))
    
    # Validate amount
    try:
        amount = float(amount_str)
        if amount <= 0:
            errors.append(("amount", "Amount must be greater than zero"))
    except (ValueError, TypeError):
        errors.append(("amount", "Amount must be a valid number"))
    
    # Validate currency
    if not currency or len(currency) != 3:
        errors.append(("currency", "Currency must be a 3-letter code"))
    elif not currency.isupper():
        errors.append(("currency", "Currency code must be uppercase"))
    
    # Validate account_id
    if not account_id or not account_id.strip():
        errors.append(("account_id", "Account ID cannot be empty"))
    elif not re.match(r'^[A-Z0-9]+$', account_id):
        errors.append(("account_id", "Account ID must contain only uppercase letters and numbers"))
    
    # Validate transaction_type
    valid_types = ["DEPOSIT", "WITHDRAWAL", "TRANSFER", "PAYMENT"]
    if transaction_type not in valid_types:
        errors.append(("transaction_type", f"Transaction type must be one of: {', '.join(valid_types)}"))
    
    return ValidationResult(is_valid=len(errors) == 0, errors=errors)
