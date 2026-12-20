from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

@dataclass(frozen=True)
class TransactionRecord:
    transaction_id: str
    account_id: str
    amount: float
    currency: str
    timestamp: datetime
    description: Optional[str] = None
    validation_errors: List[str] = field(default_factory=list)
    processed_timestamp: Optional[datetime] = None

@dataclass(frozen=True)
class AuditTrailEntry:
    entry_id: str
    action: str
    transaction_id: Optional[str]
    timestamp: datetime
    details: Optional[str] = None

@dataclass(frozen=True)
class ComplianceReport:
    report_id: str
    generated_timestamp: datetime
    total_transactions: int
    valid_transactions: int
    invalid_transactions: int
    audit_entries: List[AuditTrailEntry]
    summary: str
