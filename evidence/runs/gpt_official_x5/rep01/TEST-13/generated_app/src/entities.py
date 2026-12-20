from dataclasses import dataclass, field
from typing import List, Optional, Dict

@dataclass
class TransactionRecord:
    transaction_id: str
    account_id: str
    amount: float
    currency: str
    timestamp: str  # ISO 8601 string
    metadata: Optional[Dict[str, str]] = field(default_factory=dict)

@dataclass
class ComplianceReport:
    processed_count: int
    valid_count: int
    invalid_count: int
    validation_errors: List[str]
    audit_trail: List['AuditTrailEntry']

@dataclass
class AuditTrailEntry:
    event_id: str
    transaction_id: Optional[str]
    event_type: str
    event_timestamp: str  # ISO 8601 string
    details: Optional[str] = None
