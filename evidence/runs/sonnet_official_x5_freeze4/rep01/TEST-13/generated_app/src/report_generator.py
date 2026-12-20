from datetime import datetime
from collections import defaultdict
from src.models import ComplianceReport
from src.database import Database


class ReportGenerator:
    def __init__(self, database: Database):
        self.database = database
    
    def generate_report(self) -> ComplianceReport:
        total_transactions = self.database.get_transaction_count()
        valid_transactions = self.database.get_valid_transaction_count()
        invalid_transactions = total_transactions - valid_transactions
        total_amount = self.database.get_total_amount()
        
        validation_errors = self.database.get_validation_errors()
        errors_by_type = defaultdict(int)
        for error in validation_errors:
            errors_by_type[error.error_type] += 1
        
        audit_entries = self.database.get_audit_entries()
        audit_entries_count = len(audit_entries)
        
        return ComplianceReport(
            report_timestamp=datetime.now(),
            total_transactions=total_transactions,
            valid_transactions=valid_transactions,
            invalid_transactions=invalid_transactions,
            total_amount=total_amount,
            validation_errors_by_type=dict(errors_by_type),
            audit_entries_count=audit_entries_count
        )
    
    def format_report(self, report: ComplianceReport) -> str:
        lines = []
        lines.append('=' * 60)
        lines.append('COMPLIANCE REPORT')
        lines.append('=' * 60)
        lines.append(f'Generated: {report.report_timestamp.strftime("%Y-%m-%d %H:%M:%S")}')
        lines.append('')
        lines.append('TRANSACTION SUMMARY')
        lines.append('-' * 60)
        lines.append(f'Total Transactions:   {report.total_transactions}')
        lines.append(f'Valid Transactions:   {report.valid_transactions}')
        lines.append(f'Invalid Transactions: {report.invalid_transactions}')
        lines.append(f'Total Amount (Valid): ${report.total_amount:,.2f}')
        lines.append('')
        
        if report.validation_errors_by_type:
            lines.append('VALIDATION ERRORS BY TYPE')
            lines.append('-' * 60)
            for error_type, count in sorted(report.validation_errors_by_type.items()):
                lines.append(f'{error_type:30s} {count:5d}')
            lines.append('')
        
        lines.append('AUDIT TRAIL')
        lines.append('-' * 60)
        lines.append(f'Total Audit Entries: {report.audit_entries_count}')
        lines.append('')
        lines.append('=' * 60)
        
        return '\n'.join(lines)
