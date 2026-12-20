from dataclasses import dataclass
from typing import List, Optional

@dataclass
class TransactionRecord:
    transaction_id: str
    account_id: str
    amount: float
    currency: str
    timestamp: str  # ISO 8601 string

@dataclass
class ComplianceReport:
    total_transactions: int
    valid_transactions: int
    invalid_transactions: int
    validation_errors: List[str]

@dataclass
class AuditTrailEntry:
    event_time: str  # ISO 8601 string
    event_type: str
    description: str
    transaction_id: Optional[str] = None
