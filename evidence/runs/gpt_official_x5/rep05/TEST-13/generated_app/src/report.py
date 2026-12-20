import json
from datetime import datetime, timezone
from typing import List
from src.entities import ComplianceReport

def generate_compliance_report(total: int, valid: int, invalid: int, errors: List[str]) -> ComplianceReport:
    return ComplianceReport(
        total_transactions=total,
        valid_transactions=valid,
        invalid_transactions=invalid,
        validation_errors=errors
    )

def write_report_to_file(report: ComplianceReport, file_path: str) -> None:
    data = {
        "total_transactions": report.total_transactions,
        "valid_transactions": report.valid_transactions,
        "invalid_transactions": report.invalid_transactions,
        "validation_errors": report.validation_errors,
        "generated_at": datetime.now(timezone.utc).isoformat()
    }
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)
