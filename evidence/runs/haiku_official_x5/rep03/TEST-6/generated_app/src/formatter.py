def format_expense_table(expenses):
    if not expenses:
        return 'No expenses found.'
    
    lines = []
    lines.append(f"{'ID':<5} {'Category':<15} {'Amount':<12} {'Date':<12} {'Description':<30}")
    lines.append('-' * 75)
    
    for exp in expenses:
        lines.append(
            f"{exp.id:<5} {'':<15} ${exp.amount:<11.2f} {exp.date:<12} {exp.description[:29]:<30}"
        )
    
    return '\n'.join(lines)

def format_summary_table(summaries):
    if not summaries:
        return 'No summary data available.'
    
    lines = []
    lines.append(f"{'Category':<20} {'Total':<15} {'Count':<10}")
    lines.append('-' * 45)
    
    total_amount = sum(s.total for s in summaries)
    for summary in summaries:
        lines.append(
            f"{summary.category:<20} ${summary.total:<14.2f} {summary.count:<10}"
        )
    
    lines.append('-' * 45)
    lines.append(f"{'TOTAL':<20} ${total_amount:<14.2f}")
    
    return '\n'.join(lines)

def format_message(message, message_type='info'):
    if message_type == 'error':
        return f'[ERROR] {message}'
    elif message_type == 'success':
        return f'[OK] {message}'
    else:
        return f'[INFO] {message}'
