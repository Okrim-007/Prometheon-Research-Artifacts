def format_grid_string(grid):
    lines = []
    for i, row in enumerate(grid):
        if i % 3 == 0 and i != 0:
            lines.append("------+-------+------")
        row_str = ""
        for j, cell in enumerate(row):
            if j % 3 == 0 and j != 0:
                row_str += "| "
            row_str += str(cell) if cell != 0 else "."
            row_str += " "
        lines.append(row_str.rstrip())
    return "\n".join(lines)

def display_grid(grid):
    print(format_grid_string(grid))
