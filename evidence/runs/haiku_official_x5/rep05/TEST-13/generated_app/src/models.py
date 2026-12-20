from dataclasses import dataclass
from datetime import datetime

@dataclass
class Transaction:
    account_number: str
    amount: float
    transaction_date: str
    description: str
    processing_timestamp: datetime = None

@dataclass
class ValidationError:
    transaction_id: int
    error_type: str
    field_name: str
    error_message: str
    timestamp: datetime = None

@dataclass
class AuditTrail:
    action: str
    details: str
    timestamp: datetime = None
    transaction_id: int = None

@dataclass
class ComplianceReport:
    report_id: int
    generated_at: datetime
    total_transactions: int
    total_errors: int
    error_summary: str
    audit_summary: str
