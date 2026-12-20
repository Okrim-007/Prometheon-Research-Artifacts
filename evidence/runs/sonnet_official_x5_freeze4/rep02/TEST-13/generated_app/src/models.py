from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Transaction:
    transaction_id: str
    timestamp: str
    amount: float
    currency: str
    account_id: str
    transaction_type: str
    description: Optional[str] = None


@dataclass
class ValidationError:
    transaction_id: str
    field_name: str
    error_message: str
    timestamp: str


@dataclass
class AuditEntry:
    entry_id: int
    timestamp: str
    operation: str
    details: str


@dataclass
class ComplianceReport:
    generated_at: str
    total_transactions: int
    valid_transactions: int
    invalid_transactions: int
    total_amount: float
    validation_errors: list
    audit_trail: list
