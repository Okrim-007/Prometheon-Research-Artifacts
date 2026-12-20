from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Transaction:
    transaction_id: str
    timestamp: datetime
    amount: float
    currency: str
    account_id: str
    transaction_type: str
    description: Optional[str] = None


@dataclass
class ValidationError:
    transaction_id: str
    field_name: str
    error_message: str
    timestamp: datetime


@dataclass
class AuditEntry:
    transaction_id: str
    action: str
    timestamp: datetime
    details: Optional[str] = None
