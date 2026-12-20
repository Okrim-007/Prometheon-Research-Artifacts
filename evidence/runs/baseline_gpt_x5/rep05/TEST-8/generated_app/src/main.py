from collections import deque

# State representation:
# (farmer_side, wolf_side, goat_side, cabbage_side)
# Each is 0 (left) or 1 (right)
# Goal: all 1

# Constraints:
# - Wolf and goat alone without farmer => wolf eats goat
# - Goat and cabbage alone without farmer => goat eats cabbage

# Moves:
# Farmer crosses alone or with one of wolf, goat, cabbage


def is_valid(state):
    f, w, g, c = state
    # If farmer not with goat:
    if f != g:
        # wolf and goat alone?
        if w == g:
            return False
        # goat and cabbage alone?
        if g == c:
            return False
    return True


def get_neighbors(state):
    f, w, g, c = state
    new_side = 1 - f
    neighbors = []

    # Farmer crosses alone
    new_state = (new_side, w, g, c)
    if is_valid(new_state):
        neighbors.append(new_state)

    # Farmer crosses with wolf
    if w == f:
        new_state = (new_side, new_side, g, c)
        if is_valid(new_state):
            neighbors.append(new_state)

    # Farmer crosses with goat
    if g == f:
        new_state = (new_side, w, new_side, c)
        if is_valid(new_state):
            neighbors.append(new_state)

    # Farmer crosses with cabbage
    if c == f:
        new_state = (new_side, w, g, new_side)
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


def state_to_str(state):
    f, w, g, c = state
    sides = ['Left', 'Right']
    return f"Farmer: {sides[f]}, Wolf: {sides[w]}, Goat: {sides[g]}, Cabbage: {sides[c]}"


def solve():
    start = (0, 0, 0, 0)
    goal = (1, 1, 1, 1)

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


def main():
    path = solve()
    if path is None:
        print("No solution found.")
        return

    print(f"Solution found in {len(path)-1} moves:")
    for i, state in enumerate(path):
        print(f"Step {i}: {state_to_str(state)}")


if __name__ == "__main__":
    main()
