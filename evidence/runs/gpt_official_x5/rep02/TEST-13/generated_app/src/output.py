import json
from src.entities import ComplianceReport
from typing import Any

class ComplianceReportEncoder(json.JSONEncoder):
    def default(self, o: Any) -> Any:
        if hasattr(o, '__dataclass_fields__'):
            d = {k: getattr(o, k) for k in o.__dataclass_fields__}
            # Convert datetime to ISO format
            for k, v in d.items():
                if isinstance(v, list):
                    d[k] = [self.default(i) if hasattr(i, '__dataclass_fields__') else i for i in v]
                elif hasattr(v, 'isoformat'):
                    d[k] = v.isoformat()
            return d
        return super().default(o)

def write_report_to_file(report: ComplianceReport, file_path: str) -> None:
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, cls=ComplianceReportEncoder, indent=2, sort_keys=True)
