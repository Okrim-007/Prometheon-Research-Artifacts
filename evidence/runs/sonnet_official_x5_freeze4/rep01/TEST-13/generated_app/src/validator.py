from typing import List
from src.models import Transaction, ValidationError


class TransactionValidator:
    def __init__(self):
        self.supported_currencies = ['USD', 'EUR', 'GBP', 'JPY', 'CHF']
        self.max_amount = 1000000.0
        self.min_amount = 0.01
    
    def validate(self, transaction: Transaction) -> List[ValidationError]:
        errors = []
        
        # Validate amount
        if transaction.amount < self.min_amount:
            errors.append(ValidationError(
                transaction_id=transaction.transaction_id,
                error_type='amount_too_low',
                error_message=f'Amount {transaction.amount} is below minimum {self.min_amount}',
                field_name='amount'
            ))
        
        if transaction.amount > self.max_amount:
            errors.append(ValidationError(
                transaction_id=transaction.transaction_id,
                error_type='amount_too_high',
                error_message=f'Amount {transaction.amount} exceeds maximum {self.max_amount}',
                field_name='amount'
            ))
        
        # Validate currency
        if transaction.currency not in self.supported_currencies:
            errors.append(ValidationError(
                transaction_id=transaction.transaction_id,
                error_type='invalid_currency',
                error_message=f'Currency {transaction.currency} is not supported',
                field_name='currency'
            ))
        
        # Validate accounts
        if transaction.account_from == transaction.account_to:
            errors.append(ValidationError(
                transaction_id=transaction.transaction_id,
                error_type='same_account',
                error_message='Source and destination accounts cannot be the same',
                field_name='account_from,account_to'
            ))
        
        if not transaction.account_from or len(transaction.account_from) < 5:
            errors.append(ValidationError(
                transaction_id=transaction.transaction_id,
                error_type='invalid_account',
                error_message='Invalid source account format',
                field_name='account_from'
            ))
        
        if not transaction.account_to or len(transaction.account_to) < 5:
            errors.append(ValidationError(
                transaction_id=transaction.transaction_id,
                error_type='invalid_account',
                error_message='Invalid destination account format',
                field_name='account_to'
            ))
        
        return errors
    
    def validate_batch(self, transactions: List[Transaction]) -> List[ValidationError]:
        all_errors = []
        for transaction in transactions:
            errors = self.validate(transaction)
            all_errors.extend(errors)
        return all_errors
