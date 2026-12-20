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

@dataclass
class AuditTrailEntry:
    transaction_id: str
    processed_timestamp: datetime
    status: str
    message: Optional[str] = None

@dataclass
class ComplianceReport:
    processed_count: int
    failed_count: int
    audit_trail: List[AuditTrailEntry]
    validation_errors: List[str]
    processing_start: datetime
    processing_end: datetime
