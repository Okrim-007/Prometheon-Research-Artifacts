from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Transaction:
    transaction_id: str
    timestamp: datetime
    amount: float
    currency: str
    account_from: str
    account_to: str
    description: str
    
    def __post_init__(self):
        if isinstance(self.timestamp, str):
            self.timestamp = datetime.fromisoformat(self.timestamp)


@dataclass
class ValidationError:
    transaction_id: str
    error_type: str
    error_message: str
    field_name: Optional[str] = None


@dataclass
class AuditEntry:
    entry_id: Optional[int]
    timestamp: datetime
    operation: str
    details: str
    transaction_id: Optional[str] = None


@dataclass
class ComplianceReport:
    report_timestamp: datetime
    total_transactions: int
    valid_transactions: int
    invalid_transactions: int
    total_amount: float
    validation_errors_by_type: dict
    audit_entries_count: int
