from datetime import datetime
from typing import List, Tuple

from src.database import query_audit_entries, query_validation_errors


def generate_compliance_report(db_path: str = "compliance.db") -> str:
    """Generate a human-readable compliance report with audit trail and validation errors."""
    report_lines = []
    
    report_lines.append("="*80)
    report_lines.append("COMPLIANCE REPORT")
    report_lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_lines.append("="*80)
    report_lines.append("")
    
    # Validation Errors Section
    report_lines.append("-" * 80)
    report_lines.append("VALIDATION ERRORS")
    report_lines.append("-" * 80)
    
    validation_errors = query_validation_errors(db_path)
    
    if validation_errors:
        for transaction_id, field_name, error_message, timestamp in validation_errors:
            report_lines.append(f"Transaction: {transaction_id}")
            report_lines.append(f"  Field: {field_name}")
            report_lines.append(f"  Error: {error_message}")
            report_lines.append(f"  Time: {timestamp}")
            report_lines.append("")
    else:
        report_lines.append("No validation errors found.")
        report_lines.append("")
    
    # Audit Trail Section
    report_lines.append("-" * 80)
    report_lines.append("AUDIT TRAIL")
    report_lines.append("-" * 80)
    
    audit_entries = query_audit_entries(db_path)
    
    if audit_entries:
        for transaction_id, action, timestamp, details in audit_entries:
            report_lines.append(f"Transaction: {transaction_id}")
            report_lines.append(f"  Action: {action}")
            report_lines.append(f"  Time: {timestamp}")
            if details:
                report_lines.append(f"  Details: {details}")
            report_lines.append("")
    else:
        report_lines.append("No audit entries found.")
        report_lines.append("")
    
    # Summary Section
    report_lines.append("-" * 80)
    report_lines.append("SUMMARY")
    report_lines.append("-" * 80)
    report_lines.append(f"Total Validation Errors: {len(validation_errors)}")
    report_lines.append(f"Total Audit Entries: {len(audit_entries)}")
    report_lines.append("="*80)
    
    return "\n".join(report_lines)
