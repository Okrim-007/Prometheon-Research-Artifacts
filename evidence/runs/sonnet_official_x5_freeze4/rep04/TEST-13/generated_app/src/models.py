from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Transaction:
    transaction_id: str
    timestamp: datetime
    amount: float
    currency: str
    account_id: str
    transaction_type: str
    description: Optional[str] = None


@dataclass
class ValidationError:
    transaction_id: str
    error_type: str
    error_message: str
    timestamp: datetime


@dataclass
class AuditEntry:
    entry_id: Optional[int]
    timestamp: datetime
    operation: str
    details: str
    user: str = "system"


@dataclass
class ComplianceReport:
    report_id: str
    generated_at: datetime
    total_transactions: int
    valid_transactions: int
    invalid_transactions: int
    total_amount: float
    validation_errors: list[ValidationError]
    summary: str
