import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List
from src.database import get_connection
from src.audit import get_all_audit_entries
from src.models import ComplianceReport


def calculate_statistics(transactions: List[Dict[str, Any]], valid_count: int) -> Dict[str, Any]:
    total_transactions = len(transactions)
    invalid_count = total_transactions - valid_count
    
    total_amount = 0.0
    for transaction in transactions:
        try:
            amount = float(transaction.get('amount', 0))
            total_amount += amount
        except (ValueError, TypeError):
            continue
    
    return {
        'total_transactions': total_transactions,
        'valid_transactions': valid_count,
        'invalid_transactions': invalid_count,
        'total_amount': round(total_amount, 2)
    }


def get_validation_errors() -> List[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT error_id, transaction_id, field_name, error_message, timestamp
        FROM validation_errors
        ORDER BY timestamp
    """)
    
    errors = []
    for row in cursor.fetchall():
        errors.append({
            'error_id': row['error_id'],
            'transaction_id': row['transaction_id'],
            'field_name': row['field_name'],
            'error_message': row['error_message'],
            'timestamp': row['timestamp']
        })
    
    return errors


def format_report(stats: Dict[str, Any], audit_entries: List[Dict[str, Any]], validation_errors: List[Dict[str, Any]]) -> ComplianceReport:
    generated_at = datetime.now().isoformat()
    
    return ComplianceReport(
        generated_at=generated_at,
        total_transactions=stats['total_transactions'],
        valid_transactions=stats['valid_transactions'],
        invalid_transactions=stats['invalid_transactions'],
        total_amount=stats['total_amount'],
        audit_entries=audit_entries,
        validation_errors=validation_errors
    )


def write_report_to_file(report: ComplianceReport, output_path: str):
    report_dict = {
        'generated_at': report.generated_at,
        'summary': {
            'total_transactions': report.total_transactions,
            'valid_transactions': report.valid_transactions,
            'invalid_transactions': report.invalid_transactions,
            'total_amount': report.total_amount
        },
        'audit_entries': report.audit_entries,
        'validation_errors': report.validation_errors
    }
    
    output_file = Path(output_path)
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(report_dict, f, indent=2)


def generate_compliance_report(transactions: List[Dict[str, Any]], valid_count: int, output_path: str):
    stats = calculate_statistics(transactions, valid_count)
    audit_entries = get_all_audit_entries()
    validation_errors = get_validation_errors()
    
    report = format_report(stats, audit_entries, validation_errors)
    write_report_to_file(report, output_path)
    
    return report
