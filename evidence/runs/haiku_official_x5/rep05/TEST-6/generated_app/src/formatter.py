from src.models import Summary, Expense

def format_expense_table(expenses: list[tuple[Expense, str]]) -> str:
    if not expenses:
        return "No expenses found."
    
    lines = []
    lines.append(f"{'Date':<12} {'Category':<15} {'Amount':<12} {'Description':<30}")
    lines.append("-" * 70)
    
    for exp, cat_name in expenses:
        lines.append(f"{exp.date:<12} {cat_name:<15} ${str(exp.amount):<11} {exp.description:<30}")
    
    return "\n".join(lines)

def format_summary_table(summaries: list[Summary], total: str) -> str:
    if not summaries:
        return "No expenses recorded."
    
    lines = []
    lines.append(f"{'Category':<20} {'Total':<15} {'Count':<8}")
    lines.append("-" * 45)
    
    for summary in summaries:
        lines.append(f"{summary.category:<20} ${str(summary.total):<14} {summary.count:<8}")
    
    lines.append("-" * 45)
    lines.append(f"{'TOTAL':<20} ${total:<14}")
    
    return "\n".join(lines)

def format_message(msg: str, msg_type: str = "info") -> str:
    if msg_type == "error":
        return f"[ERROR] {msg}"
    elif msg_type == "success":
        return f"[OK] {msg}"
    else:
        return f"[INFO] {msg}"
