from dataclasses import dataclass
from typing import Optional, List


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
    

@dataclass
class ValidationError:
    transaction_id: str
    field_name: str
    error_message: str
    timestamp: str
    

@dataclass
class AuditEntry:
    entry_id: Optional[int]
    transaction_id: str
    action: str
    timestamp: str
    details: str
    

@dataclass
class ComplianceReport:
    report_timestamp: str
    total_transactions: int
    valid_transactions: int
    invalid_transactions: int
    total_amount: float
    validation_errors: List[ValidationError]
    audit_entries: List[AuditEntry]
