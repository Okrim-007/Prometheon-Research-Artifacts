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
    action: str
    timestamp: datetime
    details: str

@dataclass
class ComplianceReport:
    transactions: List[TransactionRecord]
    audit_trail: List[AuditTrailEntry]
    generated_at: datetime