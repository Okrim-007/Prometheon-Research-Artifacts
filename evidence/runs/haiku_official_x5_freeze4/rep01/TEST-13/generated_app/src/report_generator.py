from datetime import datetime
from pathlib import Path
from typing import List, Dict

def generate_compliance_report(total_records: int, valid_records: int, invalid_records: int, validation_errors: List[Dict], audit_entry_id: int) -> str:
    timestamp = datetime.utcnow().isoformat() + 'Z'
    
    report_lines = [
        '=== COMPLIANCE REPORT ===',
        f'Generated: {timestamp}',
        f'Audit Entry ID: {audit_entry_id}',
        '',
        '--- SUMMARY ---',
        f'Total Records: {total_records}',
        f'Valid Records: {valid_records}',
        f'Invalid Records: {invalid_records}',
        f'Validation Rate: {(valid_records / total_records * 100):.2f}%' if total_records > 0 else 'Validation Rate: N/A',
        ''
    ]
    
    if validation_errors:
        report_lines.append('--- VALIDATION ERRORS ---')
        error_summary = {}
        for error in validation_errors:
            error_type = error.get('error_type', 'UNKNOWN')
            error_summary[error_type] = error_summary.get(error_type, 0) + 1
        
        for error_type, count in sorted(error_summary.items()):
            report_lines.append(f'{error_type}: {count}')
        report_lines.append('')
    
    report_lines.append('=== END REPORT ===')
    
    return '\n'.join(report_lines)

def write_report_to_file(report_content: str, output_path: str) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(report_content)
