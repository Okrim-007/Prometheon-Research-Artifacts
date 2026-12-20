from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

@dataclass
class TransactionRecord:
    transaction_id: str
    date: datetime
    amount: float
    currency: str
    description: str

@dataclass
class AuditTrailEntry:
    timestamp: datetime
    action: str
    details: str

@dataclass
class ComplianceReport:
    processed_at: datetime
    total_transactions: int
    valid_transactions: int
    invalid_transactions: int
    validation_errors: List[str] = field(default_factory=list)
    audit_trail: List[AuditTrailEntry] = field(default_factory=list)
