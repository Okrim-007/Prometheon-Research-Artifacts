from typing import List
from src.models import ComplianceReport, ValidationError, AuditEntry
from src.database import Database, query_transactions, query_validation_errors, query_audit_entries
from src.timestamp_util import get_current_timestamp


class ReportGenerator:
    def __init__(self, db: Database):
        self.db = db
        
    def generate(self) -> ComplianceReport:
        """Generate a compliance report from database data."""
        transactions = query_transactions(self.db)
        validation_errors = query_validation_errors(self.db)
        audit_entries = query_audit_entries(self.db)
        
        total_transactions = len(transactions) + len(set(e.transaction_id for e in validation_errors if e.transaction_id not in [t.transaction_id for t in transactions]))
        valid_transactions = len(transactions)
        invalid_transactions = total_transactions - valid_transactions
        total_amount = sum(t.amount for t in transactions)
        
        return ComplianceReport(
            report_timestamp=get_current_timestamp(),
            total_transactions=total_transactions,
            valid_transactions=valid_transactions,
            invalid_transactions=invalid_transactions,
            total_amount=total_amount,
            validation_errors=validation_errors,
            audit_entries=audit_entries
        )
        
    def format_report(self, report: ComplianceReport) -> str:
        """Format compliance report as human-readable text."""
        lines = []
        lines.append("=" * 80)
        lines.append("COMPLIANCE REPORT")
        lines.append("=" * 80)
        lines.append(f"Generated: {report.report_timestamp}")
        lines.append("")
        lines.append("SUMMARY")
        lines.append("-" * 80)
        lines.append(f"Total Transactions Processed: {report.total_transactions}")
        lines.append(f"Valid Transactions: {report.valid_transactions}")
        lines.append(f"Invalid Transactions: {report.invalid_transactions}")
        lines.append(f"Total Amount (Valid): ${report.total_amount:,.2f}")
        lines.append("")
        
        if report.validation_errors:
            lines.append("VALIDATION ERRORS")
            lines.append("-" * 80)
            for error in report.validation_errors:
                lines.append(f"Transaction: {error.transaction_id}")
                lines.append(f"  Field: {error.field_name}")
                lines.append(f"  Error: {error.error_message}")
                lines.append(f"  Timestamp: {error.timestamp}")
                lines.append("")
        else:
            lines.append("No validation errors found.")
            lines.append("")
            
        lines.append("AUDIT TRAIL")
        lines.append("-" * 80)
        for entry in report.audit_entries:
            lines.append(f"[{entry.timestamp}] {entry.action}")
            lines.append(f"  Transaction: {entry.transaction_id}")
            lines.append(f"  Details: {entry.details}")
            lines.append("")
            
        lines.append("=" * 80)
        lines.append("END OF REPORT")
        lines.append("=" * 80)
        
        return "\n".join(lines)


def generate_compliance_report(db: Database) -> ComplianceReport:
    """Generate a compliance report from the database."""
    generator = ReportGenerator(db)
    return generator.generate()
