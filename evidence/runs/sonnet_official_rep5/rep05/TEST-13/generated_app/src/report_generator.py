from src.database import Database, query_transactions, query_validation_errors, query_audit_entries
from src.models import ComplianceReport
from src.utils import get_iso_timestamp, safe_file_write


def generate_compliance_report(db: Database, output_path: str) -> ComplianceReport:
    # Query all data
    transactions = query_transactions(db)
    validation_errors = query_validation_errors(db)
    audit_entries = query_audit_entries(db)

    # Calculate statistics
    total_transactions = len(transactions)
    valid_transactions = total_transactions
    invalid_transactions = len(set(e.transaction_id for e in validation_errors))
    total_amount = sum(t.amount for t in transactions)

    # Create report object
    report = ComplianceReport(
        generated_at=get_iso_timestamp(),
        total_transactions=total_transactions,
        valid_transactions=valid_transactions,
        invalid_transactions=invalid_transactions,
        total_amount=total_amount,
        validation_errors=validation_errors,
        audit_entries=audit_entries
    )

    # Format report as text
    report_text = format_report(report)

    # Write to file
    safe_file_write(output_path, report_text)

    return report


def format_report(report: ComplianceReport) -> str:
    lines = []
    lines.append('=' * 80)
    lines.append('COMPLIANCE REPORT')
    lines.append('=' * 80)
    lines.append(f'Generated: {report.generated_at}')
    lines.append('')

    lines.append('SUMMARY')
    lines.append('-' * 80)
    lines.append(f'Total Transactions Processed: {report.total_transactions}')
    lines.append(f'Valid Transactions: {report.valid_transactions}')
    lines.append(f'Invalid Transactions: {report.invalid_transactions}')
    lines.append(f'Total Transaction Amount: {report.total_amount:.2f}')
    lines.append('')

    if report.validation_errors:
        lines.append('VALIDATION ERRORS')
        lines.append('-' * 80)
        for error in report.validation_errors:
            lines.append(f'Row {error.row_number} | Transaction: {error.transaction_id}')
            lines.append(f'  Field: {error.field_name}')
            lines.append(f'  Error: {error.error_message}')
            lines.append(f'  Time: {error.timestamp}')
            lines.append('')
    else:
        lines.append('VALIDATION ERRORS')
        lines.append('-' * 80)
        lines.append('No validation errors found.')
        lines.append('')

    lines.append('AUDIT TRAIL')
    lines.append('-' * 80)
    for entry in report.audit_entries:
        lines.append(f'{entry.timestamp} | {entry.action}')
        lines.append(f'  Details: {entry.details}')
        if entry.record_count is not None:
            lines.append(f'  Records: {entry.record_count}')
        lines.append('')

    lines.append('=' * 80)
    lines.append('END OF REPORT')
    lines.append('=' * 80)

    return '\n'.join(lines)
