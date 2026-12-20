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

@dataclass(frozen=True)
class ComplianceReport:
    report_id: str
    generated_at: datetime
    total_transactions: int
    valid_transactions: int
    invalid_transactions: int
    validation_errors: List[str] = field(default_factory=list)
    audit_trail_entries: List['AuditTrailEntry'] = field(default_factory=list)

@dataclass(frozen=True)
class AuditTrailEntry:
    entry_id: str
    timestamp: datetime
    action: str
    details: str
