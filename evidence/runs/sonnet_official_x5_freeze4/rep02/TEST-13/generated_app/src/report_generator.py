from src.models import ComplianceReport
from src.database import Database, get_all_transactions, get_all_validation_errors, get_all_audit_entries
from datetime import datetime


class ReportGenerator:
    def __init__(self):
        pass


def generate_compliance_report(db: Database) -> ComplianceReport:
    transactions = get_all_transactions(db)
    validation_errors = get_all_validation_errors(db)
    audit_trail = get_all_audit_entries(db)

    # Calculate statistics
    total_transactions = len(transactions)
    
    # Get unique transaction IDs with errors
    error_transaction_ids = set(error.transaction_id for error in validation_errors)
    invalid_transactions = len(error_transaction_ids)
    valid_transactions = total_transactions - invalid_transactions

    # Calculate total amount (only valid transactions)
    total_amount = sum(
        t.amount for t in transactions 
        if t.transaction_id not in error_transaction_ids
    )

    # Format validation errors for report
    error_list = [
        {
            'transaction_id': error.transaction_id,
            'field_name': error.field_name,
            'error_message': error.error_message,
            'timestamp': error.timestamp
        }
        for error in validation_errors
    ]

    # Format audit trail for report
    audit_list = [
        {
            'entry_id': entry.entry_id,
            'timestamp': entry.timestamp,
            'operation': entry.operation,
            'details': entry.details
        }
        for entry in audit_trail
    ]

    return ComplianceReport(
        generated_at=datetime.now().isoformat(),
        total_transactions=total_transactions,
        valid_transactions=valid_transactions,
        invalid_transactions=invalid_transactions,
        total_amount=total_amount,
        validation_errors=error_list,
        audit_trail=audit_list
    )


def format_report(report: ComplianceReport) -> str:
    lines = []
    lines.append("=" * 80)
    lines.append("COMPLIANCE REPORT")
    lines.append("=" * 80)
    lines.append(f"Generated at: {report.generated_at}")
    lines.append("")
    lines.append("SUMMARY")
    lines.append("-" * 80)
    lines.append(f"Total Transactions: {report.total_transactions}")
    lines.append(f"Valid Transactions: {report.valid_transactions}")
    lines.append(f"Invalid Transactions: {report.invalid_transactions}")
    lines.append(f"Total Amount (Valid): ${report.total_amount:,.2f}")
    lines.append("")

    if report.validation_errors:
        lines.append("VALIDATION ERRORS")
        lines.append("-" * 80)
        for error in report.validation_errors:
            lines.append(f"Transaction ID: {error['transaction_id']}")
            lines.append(f"  Field: {error['field_name']}")
            lines.append(f"  Error: {error['error_message']}")
            lines.append(f"  Timestamp: {error['timestamp']}")
            lines.append("")

    if report.audit_trail:
        lines.append("AUDIT TRAIL")
        lines.append("-" * 80)
        for entry in report.audit_trail:
            lines.append(f"[{entry['timestamp']}] {entry['operation']}")
            lines.append(f"  {entry['details']}")
            lines.append("")

    lines.append("=" * 80)
    return "\n".join(lines)
