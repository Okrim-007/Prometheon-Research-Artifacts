import csv
from datetime import datetime
from pathlib import Path
from src.database import query_validation_errors, query_audit_trail, query_all_transactions, insert_compliance_report

def generate_compliance_report(conn, output_path=None):
    timestamp = datetime.now()
    transactions = query_all_transactions(conn)
    errors = query_validation_errors(conn)
    audit_entries = query_audit_trail(conn)
    
    total_transactions = len(transactions)
    total_errors = len(errors)
    error_summary = aggregate_validation_errors(errors)
    audit_summary = compile_audit_summary(audit_entries)
    
    report_id = insert_compliance_report(conn, timestamp, total_transactions, total_errors, error_summary, audit_summary)
    
    if output_path:
        export_report_to_csv(report_id, timestamp, total_transactions, total_errors, error_summary, audit_summary, output_path)
    
    return report_id

def aggregate_validation_errors(errors):
    error_counts = {}
    for error in errors:
        error_type = error[2] if len(error) > 2 else 'UNKNOWN'
        error_counts[error_type] = error_counts.get(error_type, 0) + 1
    
    summary_lines = [f'{error_type}: {count}' for error_type, count in sorted(error_counts.items())]
    return '; '.join(summary_lines) if summary_lines else 'No validation errors'

def compile_audit_summary(audit_entries):
    action_counts = {}
    for entry in audit_entries:
        action = entry[1] if len(entry) > 1 else 'UNKNOWN'
        action_counts[action] = action_counts.get(action, 0) + 1
    
    summary_lines = [f'{action}: {count}' for action, count in sorted(action_counts.items())]
    return '; '.join(summary_lines) if summary_lines else 'No audit entries'

def calculate_metrics(transactions, errors):
    total = len(transactions)
    error_count = len(errors)
    success_rate = ((total - error_count) / total * 100) if total > 0 else 0
    return {
        'total_transactions': total,
        'total_errors': error_count,
        'success_rate': round(success_rate, 2)
    }

def export_report_to_csv(report_id, timestamp, total_transactions, total_errors, error_summary, audit_summary, output_path):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Compliance Report'])
        writer.writerow(['Report ID', report_id])
        writer.writerow(['Generated At', timestamp.isoformat()])
        writer.writerow(['Total Transactions', total_transactions])
        writer.writerow(['Total Errors', total_errors])
        writer.writerow(['Error Summary', error_summary])
        writer.writerow(['Audit Summary', audit_summary])
