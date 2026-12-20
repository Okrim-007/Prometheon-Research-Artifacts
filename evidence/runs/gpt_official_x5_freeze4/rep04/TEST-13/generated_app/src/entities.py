from dataclasses import dataclass, field
from typing import Optional, List
from datetime import datetime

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
    total_amount: float
    currency: str
    invalid_transactions: int
    generated_at: datetime

@dataclass
class AuditTrailEntry:
    action: str
    timestamp: datetime
    details: str
