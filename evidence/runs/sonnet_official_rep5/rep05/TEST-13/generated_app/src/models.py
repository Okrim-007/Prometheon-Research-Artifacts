from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Transaction:
    transaction_id: str
    timestamp: str
    amount: float
    currency: str
    sender: str
    receiver: str
    transaction_type: str
    status: str
    row_number: Optional[int] = None


@dataclass
class ValidationError:
    transaction_id: str
    row_number: int
    field_name: str
    error_message: str
    timestamp: str


@dataclass
class AuditEntry:
    timestamp: str
    action: str
    details: str
    record_count: Optional[int] = None


@dataclass
class ComplianceReport:
    generated_at: str
    total_transactions: int
    valid_transactions: int
    invalid_transactions: int
    total_amount: float
    validation_errors: list
    audit_entries: list
