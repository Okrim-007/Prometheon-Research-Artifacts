from datetime import datetime, timedelta
from src.models import Transaction, ValidationError


class TransactionValidator:
    def __init__(self):
        self.validation_errors = []

    def validate(self, transaction: Transaction) -> bool:
        self.validation_errors = []
        is_valid = True
        
        if not self._validate_amount(transaction):
            is_valid = False
        
        if not self._validate_currency(transaction):
            is_valid = False
        
        if not self._validate_transaction_type(transaction):
            is_valid = False
        
        if not self._validate_timestamp(transaction):
            is_valid = False
        
        if not self._validate_account_id(transaction):
            is_valid = False
        
        return is_valid

    def _validate_amount(self, transaction: Transaction) -> bool:
        if transaction.amount <= 0:
            self.validation_errors.append(
                ValidationError(
                    transaction_id=transaction.transaction_id,
                    error_type="INVALID_AMOUNT",
                    error_message=f"Amount must be positive, got {transaction.amount}",
                    timestamp=datetime.now()
                )
            )
            return False
        
        if transaction.amount > 1000000:
            self.validation_errors.append(
                ValidationError(
                    transaction_id=transaction.transaction_id,
                    error_type="AMOUNT_EXCEEDS_LIMIT",
                    error_message=f"Amount {transaction.amount} exceeds maximum limit of 1000000",
                    timestamp=datetime.now()
                )
            )
            return False
        
        return True

    def _validate_currency(self, transaction: Transaction) -> bool:
        valid_currencies = ['USD', 'EUR', 'GBP', 'JPY', 'CAD', 'AUD']
        if transaction.currency not in valid_currencies:
            self.validation_errors.append(
                ValidationError(
                    transaction_id=transaction.transaction_id,
                    error_type="INVALID_CURRENCY",
                    error_message=f"Currency {transaction.currency} not in allowed list: {valid_currencies}",
                    timestamp=datetime.now()
                )
            )
            return False
        return True

    def _validate_transaction_type(self, transaction: Transaction) -> bool:
        valid_types = ['DEPOSIT', 'WITHDRAWAL', 'TRANSFER', 'PAYMENT']
        if transaction.transaction_type not in valid_types:
            self.validation_errors.append(
                ValidationError(
                    transaction_id=transaction.transaction_id,
                    error_type="INVALID_TRANSACTION_TYPE",
                    error_message=f"Transaction type {transaction.transaction_type} not in allowed list: {valid_types}",
                    timestamp=datetime.now()
                )
            )
            return False
        return True

    def _validate_timestamp(self, transaction: Transaction) -> bool:
        now = datetime.now()
        future_limit = now + timedelta(days=1)
        past_limit = now - timedelta(days=365 * 5)
        
        if transaction.timestamp > future_limit:
            self.validation_errors.append(
                ValidationError(
                    transaction_id=transaction.transaction_id,
                    error_type="FUTURE_TIMESTAMP",
                    error_message=f"Transaction timestamp {transaction.timestamp} is in the future",
                    timestamp=datetime.now()
                )
            )
            return False
        
        if transaction.timestamp < past_limit:
            self.validation_errors.append(
                ValidationError(
                    transaction_id=transaction.transaction_id,
                    error_type="TIMESTAMP_TOO_OLD",
                    error_message=f"Transaction timestamp {transaction.timestamp} is more than 5 years old",
                    timestamp=datetime.now()
                )
            )
            return False
        
        return True

    def _validate_account_id(self, transaction: Transaction) -> bool:
        if len(transaction.account_id) < 5:
            self.validation_errors.append(
                ValidationError(
                    transaction_id=transaction.transaction_id,
                    error_type="INVALID_ACCOUNT_ID",
                    error_message=f"Account ID {transaction.account_id} is too short (minimum 5 characters)",
                    timestamp=datetime.now()
                )
            )
            return False
        return True

    def get_validation_errors(self) -> list[ValidationError]:
        return self.validation_errors
