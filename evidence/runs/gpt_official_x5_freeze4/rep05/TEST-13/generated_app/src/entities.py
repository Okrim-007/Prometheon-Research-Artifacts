from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class TransactionRecord:
    transaction_id: str
    account_id: str
    date: datetime
    amount: float
    currency: str
    description: str

@dataclass
class ComplianceReport:
    total_transactions: int
    valid_transactions: int
    invalid_transactions: int
    validation_errors: List[str] = field(default_factory=list)
    generated_at: datetime = field(default_factory=datetime.utcnow)

@dataclass
class AuditTrailEntry:
    timestamp: datetime
    action: str
    details: str
