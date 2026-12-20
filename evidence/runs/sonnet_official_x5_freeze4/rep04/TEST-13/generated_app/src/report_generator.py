from datetime import datetime
from src.models import ComplianceReport
from src.database import Database


class ReportGenerator:
    def __init__(self, database: Database):
        self.database = database

    def generate_report(self) -> ComplianceReport:
        total_transactions = self.database.get_transaction_count()
        invalid_transactions = self.database.get_validation_error_count()
        valid_transactions = total_transactions - invalid_transactions
        total_amount = self.database.get_total_amount()
        validation_errors = self.database.get_all_validation_errors()
        
        summary = self._generate_summary(
            total_transactions,
            valid_transactions,
            invalid_transactions,
            total_amount
        )
        
        report = ComplianceReport(
            report_id=f"REPORT_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            generated_at=datetime.now(),
            total_transactions=total_transactions,
            valid_transactions=valid_transactions,
            invalid_transactions=invalid_transactions,
            total_amount=total_amount,
            validation_errors=validation_errors,
            summary=summary
        )
        
        return report

    def _generate_summary(self, total: int, valid: int, invalid: int, amount: float) -> str:
        if total == 0:
            return "No transactions processed."
        
        valid_pct = (valid / total * 100) if total > 0 else 0
        invalid_pct = (invalid / total * 100) if total > 0 else 0
        
        summary = f"""Compliance Report Summary
{'=' * 50}
Total Transactions: {total}
Valid Transactions: {valid} ({valid_pct:.1f}%)
Invalid Transactions: {invalid} ({invalid_pct:.1f}%)
Total Amount: ${amount:,.2f}
"""
        
        if invalid > 0:
            summary += f"\nValidation Issues Detected: {invalid} transaction(s) failed validation.\n"
        else:
            summary += "\nAll transactions passed validation.\n"
        
        return summary

    def print_report(self, report: ComplianceReport):
        print("\n" + "=" * 70)
        print(f"COMPLIANCE REPORT: {report.report_id}")
        print(f"Generated: {report.generated_at.strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 70)
        print(report.summary)
        
        if report.validation_errors:
            print("\nValidation Errors:")
            print("-" * 70)
            for error in report.validation_errors:
                print(f"  Transaction: {error.transaction_id}")
                print(f"  Error Type: {error.error_type}")
                print(f"  Message: {error.error_message}")
                print(f"  Timestamp: {error.timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
                print("-" * 70)
        
        print("\n" + "=" * 70 + "\n")
