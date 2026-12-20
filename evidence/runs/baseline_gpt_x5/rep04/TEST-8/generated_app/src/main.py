from collections import deque

# State representation:
# (farmer_side, wolf_side, goat_side, cabbage_side)
# Each is 0 (left) or 1 (right)
# Farmer must be with any item to move it

# Initial state: all on left (0)
# Goal state: all on right (1)

# Constraints:
# - Wolf and goat alone without farmer -> goat eaten
# - Goat and cabbage alone without farmer -> cabbage eaten


def is_valid(state):
    f, w, g, c = state
    # If farmer not with goat:
    if f != g:
        # wolf and goat alone?
        if w == g:
            return False
        # goat and cabbage alone?
        if c == g:
            return False
    return True


def get_neighbors(state):
    f, w, g, c = state
    neighbors = []
    # Farmer can move alone or with one item on the same side
    current_side = f
    # Possible moves: farmer alone
    new_f = 1 - f
    # Move farmer alone
    new_state = (new_f, w, g, c)
    if is_valid(new_state):
        neighbors.append(new_state)
    # Move farmer with wolf
    if w == current_side:
        new_state = (new_f, new_f, g, c)
        if is_valid(new_state):
            neighbors.append(new_state)
    # Move farmer with goat
    if g == current_side:
        new_state = (new_f, w, new_f, c)
        if is_valid(new_state):
            neighbors.append(new_state)
    # Move farmer with cabbage
    if c == current_side:
        new_state = (new_f, w, g, new_f)
        if is_valid(new_state):
            neighbors.append(new_state)
    return neighbors


def solve():
    start = (0, 0, 0, 0)
    goal = (1, 1, 1, 1)
    queue = deque([(start, [start])])
    visited = set([start])

    while queue:
        state, path = queue.popleft()
        if state == goal:
            return path
        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return None


def format_state(state):
    f, w, g, c = state
    left = []
    right = []
    if f == 0:
        left.append('Farmer')
    else:
        right.append('Farmer')
    if w == 0:
        left.append('Wolf')
    else:
        right.append('Wolf')
    if g == 0:
        left.append('Goat')
    else:
        right.append('Goat')
    if c == 0:
        left.append('Cabbage')
    else:
        right.append('Cabbage')
    return f"Left: {', '.join(left):<25} | Right: {', '.join(right)}"


def main():
    path = solve()
    if not path:
        print("No solution found.")
        return
    print("Solution steps:")
    for i, state in enumerate(path):
        print(f"Step {i}: {format_state(state)}")


if __name__ == '__main__':
    main()
