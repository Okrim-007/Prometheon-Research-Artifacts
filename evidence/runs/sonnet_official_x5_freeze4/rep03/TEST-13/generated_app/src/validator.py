from typing import List, Optional
from src.models import Transaction, ValidationError
from src.timestamp_util import get_current_timestamp


class TransactionValidator:
    VALID_CURRENCIES = {'USD', 'EUR', 'GBP', 'JPY', 'CNY'}
    VALID_TYPES = {'transfer', 'payment', 'withdrawal', 'deposit'}
    VALID_STATUSES = {'pending', 'completed', 'failed', 'cancelled'}
    
    def __init__(self):
        self.errors: List[ValidationError] = []
        
    def validate(self, transaction: Transaction) -> bool:
        """Validate a transaction and collect errors."""
        self.errors = []
        
        # Validate transaction_id
        if not transaction.transaction_id or not transaction.transaction_id.strip():
            self.errors.append(ValidationError(
                transaction_id=transaction.transaction_id or 'UNKNOWN',
                field_name='transaction_id',
                error_message='Transaction ID cannot be empty',
                timestamp=get_current_timestamp()
            ))
            
        # Validate amount
        if transaction.amount <= 0:
            self.errors.append(ValidationError(
                transaction_id=transaction.transaction_id,
                field_name='amount',
                error_message=f'Amount must be positive, got {transaction.amount}',
                timestamp=get_current_timestamp()
            ))
            
        # Validate currency
        if transaction.currency not in self.VALID_CURRENCIES:
            self.errors.append(ValidationError(
                transaction_id=transaction.transaction_id,
                field_name='currency',
                error_message=f'Invalid currency: {transaction.currency}. Must be one of {self.VALID_CURRENCIES}',
                timestamp=get_current_timestamp()
            ))
            
        # Validate sender
        if not transaction.sender or not transaction.sender.strip():
            self.errors.append(ValidationError(
                transaction_id=transaction.transaction_id,
                field_name='sender',
                error_message='Sender cannot be empty',
                timestamp=get_current_timestamp()
            ))
            
        # Validate receiver
        if not transaction.receiver or not transaction.receiver.strip():
            self.errors.append(ValidationError(
                transaction_id=transaction.transaction_id,
                field_name='receiver',
                error_message='Receiver cannot be empty',
                timestamp=get_current_timestamp()
            ))
            
        # Validate transaction_type
        if transaction.transaction_type not in self.VALID_TYPES:
            self.errors.append(ValidationError(
                transaction_id=transaction.transaction_id,
                field_name='transaction_type',
                error_message=f'Invalid transaction type: {transaction.transaction_type}. Must be one of {self.VALID_TYPES}',
                timestamp=get_current_timestamp()
            ))
            
        # Validate status
        if transaction.status not in self.VALID_STATUSES:
            self.errors.append(ValidationError(
                transaction_id=transaction.transaction_id,
                field_name='status',
                error_message=f'Invalid status: {transaction.status}. Must be one of {self.VALID_STATUSES}',
                timestamp=get_current_timestamp()
            ))
            
        # Validate timestamp format
        if not transaction.timestamp or not transaction.timestamp.strip():
            self.errors.append(ValidationError(
                transaction_id=transaction.transaction_id,
                field_name='timestamp',
                error_message='Timestamp cannot be empty',
                timestamp=get_current_timestamp()
            ))
            
        return len(self.errors) == 0
        
    def get_errors(self) -> List[ValidationError]:
        """Return collected validation errors."""
        return self.errors


def validate_transaction(transaction: Transaction) -> tuple[bool, List[ValidationError]]:
    """Validate a transaction and return result with errors."""
    validator = TransactionValidator()
    is_valid = validator.validate(transaction)
    return is_valid, validator.get_errors()
