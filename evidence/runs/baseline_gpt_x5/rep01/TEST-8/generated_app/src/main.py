from collections import deque

# State representation:
# (farmer_side, wolf_side, goat_side, cabbage_side)
# Each is 0 (left) or 1 (right)
# Farmer must be with any item to move it.

# Rules:
# - Wolf and goat alone without farmer: wolf eats goat (invalid)
# - Goat and cabbage alone without farmer: goat eats cabbage (invalid)

# Goal: all on right side (1,1,1,1)

class WolfGoatCabbageSolver:
    def __init__(self):
        self.start = (0, 0, 0, 0)
        self.goal = (1, 1, 1, 1)

    def is_valid(self, state):
        f, w, g, c = state
        # If farmer not with wolf and goat are on same side, goat eaten
        if w == g and f != w:
            return False
        # If farmer not with goat and cabbage are on same side, cabbage eaten
        if g == c and f != g:
            return False
        return True

    def get_neighbors(self, state):
        f, w, g, c = state
        neighbors = []
        # Farmer moves alone
        new_f = 1 - f
        new_state = (new_f, w, g, c)
        if self.is_valid(new_state):
            neighbors.append(new_state)
        # Farmer moves with wolf if on same side
        if w == f:
            new_state = (new_f, new_f, g, c)
            if self.is_valid(new_state):
                neighbors.append(new_state)
        # Farmer moves with goat if on same side
        if g == f:
            new_state = (new_f, w, new_f, c)
            if self.is_valid(new_state):
                neighbors.append(new_state)
        # Farmer moves with cabbage if on same side
        if c == f:
            new_state = (new_f, w, g, new_f)
            if self.is_valid(new_state):
                neighbors.append(new_state)
        return neighbors

    def solve(self):
        queue = deque()
        queue.append((self.start, [self.start]))
        visited = set()
        visited.add(self.start)

        while queue:
            current, path = queue.popleft()
            if current == self.goal:
                return path
            for neighbor in self.get_neighbors(current):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))
        return None

    def state_to_str(self, state):
        sides = ['Left', 'Right']
        f, w, g, c = state
        return f"Farmer: {sides[f]}, Wolf: {sides[w]}, Goat: {sides[g]}, Cabbage: {sides[c]}"


def main():
    solver = WolfGoatCabbageSolver()
    solution = solver.solve()
    if solution is None:
        print("No solution found.")
        return
    print(f"Solution found in {len(solution)-1} moves:")
    for i, state in enumerate(solution):
        print(f"Step {i}: {solver.state_to_str(state)}")

if __name__ == "__main__":
    main()
