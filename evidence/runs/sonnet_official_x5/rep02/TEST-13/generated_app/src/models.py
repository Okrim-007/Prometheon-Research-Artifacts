from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime


@dataclass
class Transaction:
    transaction_id: str
    date: str
    amount: float
    account: str
    description: Optional[str] = None
    category: Optional[str] = None


@dataclass
class AuditEntry:
    audit_id: Optional[int]
    transaction_id: str
    timestamp: str
    status: str
    message: Optional[str] = None


@dataclass
class ValidationError:
    error_id: Optional[int]
    transaction_id: str
    field_name: str
    error_message: str
    timestamp: str


@dataclass
class ComplianceReport:
    generated_at: str
    total_transactions: int
    valid_transactions: int
    invalid_transactions: int
    total_amount: float
    audit_entries: List[dict]
    validation_errors: List[dict]
