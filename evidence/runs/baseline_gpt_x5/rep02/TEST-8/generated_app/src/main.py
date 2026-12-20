from collections import deque

# State representation:
# (farmer, wolf, goat, cabbage)
# Each is 0 (left bank) or 1 (right bank)

# Constraints:
# - Wolf and goat alone without farmer is invalid
# - Goat and cabbage alone without farmer is invalid

# Goal: all on right bank (1,1,1,1)


def is_valid(state):
    f, w, g, c = state
    # If farmer not with wolf and goat are together
    if w == g and f != w:
        return False
    # If farmer not with goat and cabbage are together
    if g == c and f != g:
        return False
    return True


def get_neighbors(state):
    f, w, g, c = state
    neighbors = []
    # Farmer can move alone
    new_f = 1 - f
    new_state = (new_f, w, g, c)
    if is_valid(new_state):
        neighbors.append(new_state)
    # Farmer can move with wolf
    if w == f:
        new_state = (new_f, new_f, g, c)
        if is_valid(new_state):
            neighbors.append(new_state)
    # Farmer can move with goat
    if g == f:
        new_state = (new_f, w, new_f, c)
        if is_valid(new_state):
            neighbors.append(new_state)
    # Farmer can move with cabbage
    if c == f:
        new_state = (new_f, w, g, new_f)
        if is_valid(new_state):
            neighbors.append(new_state)
    return neighbors


def reconstruct_path(came_from, current):
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    path.reverse()
    return path


def solve():
    start = (0,0,0,0)
    goal = (1,1,1,1)

    queue = deque([start])
    came_from = {}
    visited = set([start])

    while queue:
        current = queue.popleft()
        if current == goal:
            return reconstruct_path(came_from, current)
        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                came_from[neighbor] = current
                queue.append(neighbor)
    return None


def state_to_str(state):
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
    return f"Left bank: {', '.join(left) or 'None'} | Right bank: {', '.join(right) or 'None'}"


def main():
    path = solve()
    if path is None:
        print("No solution found.")
        return
    print(f"Solution found in {len(path)-1} moves:")
    for i, state in enumerate(path):
        print(f"Step {i}:")
        print(state_to_str(state))
        print()

if __name__ == '__main__':
    main()
