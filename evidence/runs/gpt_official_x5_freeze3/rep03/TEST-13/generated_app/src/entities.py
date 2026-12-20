from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

@dataclass
class TransactionRecord:
    transaction_id: str
    account_id: str
    amount: float
    currency: str
    timestamp: datetime
    validation_errors: List[str] = field(default_factory=list)
    processed_at: Optional[datetime] = None

@dataclass
class ComplianceReport:
    total_transactions: int
    valid_transactions: int
    invalid_transactions: int
    validation_error_summary: dict
    audit_entries: List['AuditTrailEntry']

@dataclass
class AuditTrailEntry:
    action: str
    transaction_id: Optional[str]
    timestamp: datetime
    details: Optional[str] = None
