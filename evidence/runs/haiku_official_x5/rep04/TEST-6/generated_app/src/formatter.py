from src.models import Expense, Summary

def format_expense_table(expenses: list[Expense], categories_map: dict) -> str:
    if not expenses:
        return "No expenses found."
    
    lines = []
    lines.append(f"{'Date':<12} {'Category':<20} {'Amount':>12} {'Description':<30}")
    lines.append("-" * 76)
    
    for exp in expenses:
        cat_name = categories_map.get(exp.category_id, "Unknown")
        lines.append(f"{exp.date:<12} {cat_name:<20} ${exp.amount:>11.2f} {exp.description:<30}")
    
    return "\n".join(lines)

def format_summary_table(summaries: list[Summary]) -> str:
    if not summaries:
        return "No expenses to summarize."
    
    lines = []
    lines.append(f"{'Category':<25} {'Total':>15} {'Count':>8}")
    lines.append("-" * 50)
    
    total_amount = sum(s.total for s in summaries)
    total_count = sum(s.count for s in summaries)
    
    for summary in summaries:
        lines.append(f"{summary.category:<25} ${summary.total:>14.2f} {summary.count:>8}")
    
    lines.append("-" * 50)
    lines.append(f"{'TOTAL':<25} ${total_amount:>14.2f} {total_count:>8}")
    
    return "\n".join(lines)

def format_message(msg: str, msg_type: str = "info") -> str:
    if msg_type == "error":
        return f"[ERROR] {msg}"
    elif msg_type == "success":
        return f"[OK] {msg}"
    else:
        return f"[INFO] {msg}"
