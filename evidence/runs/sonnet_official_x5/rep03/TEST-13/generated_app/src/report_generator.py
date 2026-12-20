from src.models import ComplianceReport
from src.database import Database, query_transactions, query_validation_errors, query_audit_entries
from src.timestamp_util import get_current_timestamp


class ReportGenerator:
    """Generates compliance reports from processed transaction data."""

    def __init__(self, db: Database):
        self.db = db

    def generate_compliance_report(self) -> ComplianceReport:
        """Generate a compliance report with statistics and audit trail."""
        # Query all data
        transactions = query_transactions(self.db)
        validation_errors = query_validation_errors(self.db)
        audit_entries = query_audit_entries(self.db)

        # Calculate statistics
        total_transactions = len(transactions)
        valid_transactions = total_transactions

        # Count unique invalid transaction IDs
        invalid_transaction_ids = set(error.transaction_id for error in validation_errors)
        invalid_transactions = len(invalid_transaction_ids)

        # Calculate total amount
        total_amount = sum(t.amount for t in transactions)

        # Create report
        report = ComplianceReport(
            report_timestamp=get_current_timestamp(),
            total_transactions=total_transactions + invalid_transactions,
            valid_transactions=valid_transactions,
            invalid_transactions=invalid_transactions,
            total_amount=total_amount,
            validation_errors=validation_errors,
            audit_entries=audit_entries
        )

        return report

    def format_report(self, report: ComplianceReport) -> str:
        """Format compliance report as human-readable text."""
        lines = []
        lines.append("=" * 80)
        lines.append("COMPLIANCE REPORT")
        lines.append("=" * 80)
        lines.append(f"Generated: {report.report_timestamp}")
        lines.append("")

        lines.append("SUMMARY STATISTICS")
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
                lines.append(f"Transaction ID: {error.transaction_id}")
                lines.append(f"  Field: {error.field_name}")
                lines.append(f"  Error: {error.error_message}")
                lines.append(f"  Timestamp: {error.timestamp}")
                lines.append("")

        if report.audit_entries:
            lines.append("AUDIT TRAIL")
            lines.append("-" * 80)
            for entry in report.audit_entries:
                lines.append(f"[{entry.timestamp}] Transaction: {entry.transaction_id}")
                lines.append(f"  Action: {entry.action}")
                if entry.details:
                    lines.append(f"  Details: {entry.details}")
                lines.append("")

        lines.append("=" * 80)
        lines.append("END OF REPORT")
        lines.append("=" * 80)

        return "\n".join(lines)


def generate_compliance_report(db: Database) -> ComplianceReport:
    """Convenience function to generate a compliance report."""
    generator = ReportGenerator(db)
    return generator.generate_compliance_report()
