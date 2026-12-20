from datetime import datetime
from pathlib import Path
from typing import List, Dict


def generate_compliance_report(db_path: str, output_path: str, audit_entries: List[Dict], validation_errors: List[Dict]):
    """Generate a human-readable compliance report."""
    
    report_lines = []
    report_lines.append("="*80)
    report_lines.append("TRANSACTION COMPLIANCE REPORT")
    report_lines.append("="*80)
    report_lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_lines.append(f"Database: {db_path}")
    report_lines.append("")
    
    # Summary section
    report_lines.append("-"*80)
    report_lines.append("SUMMARY")
    report_lines.append("-"*80)
    report_lines.append(f"Total transactions processed: {len(audit_entries)}")
    report_lines.append(f"Total validation errors: {len(validation_errors)}")
    report_lines.append("")
    
    # Validation errors section
    if validation_errors:
        report_lines.append("-"*80)
        report_lines.append("VALIDATION ERRORS")
        report_lines.append("-"*80)
        
        for error in validation_errors:
            report_lines.append(f"Row {error['row_number']}:")
            report_lines.append(f"  Field: {error['field_name']}")
            report_lines.append(f"  Error: {error['error_message']}")
            if error['raw_value']:
                report_lines.append(f"  Value: {error['raw_value']}")
            report_lines.append(f"  Detected: {error['detected_at']}")
            report_lines.append("")
    else:
        report_lines.append("-"*80)
        report_lines.append("VALIDATION ERRORS")
        report_lines.append("-"*80)
        report_lines.append("No validation errors detected.")
        report_lines.append("")
    
    # Audit trail section
    if audit_entries:
        report_lines.append("-"*80)
        report_lines.append("AUDIT TRAIL")
        report_lines.append("-"*80)
        
        for entry in audit_entries:
            report_lines.append(f"Transaction: {entry['transaction_id']}")
            report_lines.append(f"  Action: {entry['action']}")
            report_lines.append(f"  Timestamp: {entry['timestamp']}")
            if entry['details']:
                report_lines.append(f"  Details: {entry['details']}")
            report_lines.append("")
    else:
        report_lines.append("-"*80)
        report_lines.append("AUDIT TRAIL")
        report_lines.append("-"*80)
        report_lines.append("No audit entries found.")
        report_lines.append("")
    
    report_lines.append("="*80)
    report_lines.append("END OF REPORT")
    report_lines.append("="*80)
    
    # Write report to file
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(report_lines))
    
    return output_path
