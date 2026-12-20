from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class TransactionRecord:
    transaction_id: str
    account_id: str
    amount: float
    currency: str
    timestamp: datetime
    validation_errors: List[str] = field(default_factory=list)
    processed_timestamp: Optional[datetime] = None

@dataclass
class AuditTrailEntry:
    transaction_id: str
    event: str
    timestamp: datetime
    details: Optional[str] = None

@dataclass
class ComplianceReport:
    total_transactions: int
    valid_transactions: int
    invalid_transactions: int
    validation_errors_summary: dict
    audit_trail: List[AuditTrailEntry]