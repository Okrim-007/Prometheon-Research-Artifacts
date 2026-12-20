from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

@dataclass
class TransactionRecord:
    transaction_id: str
    account_id: str
    transaction_date: datetime
    amount: float
    currency: str
    description: Optional[str] = None

@dataclass
class AuditTrailEntry:
    timestamp: datetime
    action: str
    details: str

@dataclass
class ComplianceReport:
    generated_at: datetime
    total_transactions: int
    total_amount: float
    currency: str
    validation_errors: List[str] = field(default_factory=list)
    audit_trail: List[AuditTrailEntry] = field(default_factory=list)
