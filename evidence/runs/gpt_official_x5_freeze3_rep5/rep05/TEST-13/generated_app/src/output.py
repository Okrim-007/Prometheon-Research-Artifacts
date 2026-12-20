import json
from src.entities import ComplianceReport

def write_report_to_file(report: ComplianceReport, file_path: str) -> None:
    def serialize(obj):
        if hasattr(obj, '__dict__'):
            return obj.__dict__
        if isinstance(obj, (list, tuple)):
            return list(obj)
        raise TypeError(f'Object of type {obj.__class__.__name__} is not JSON serializable')

    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, default=serialize, indent=2, sort_keys=True)