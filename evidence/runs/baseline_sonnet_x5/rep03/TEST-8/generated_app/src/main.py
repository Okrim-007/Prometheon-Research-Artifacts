import sqlite3
import json
from typing import List, Tuple, Set
from dataclasses import dataclass
from collections import deque

@dataclass(frozen=True)
class State:
    left_bank: frozenset
    right_bank: frozenset
    boat_on_left: bool
    
    def __str__(self):
        left = sorted(list(self.left_bank))
        right = sorted(list(self.right_bank))
        boat = "LEFT" if self.boat_on_left else "RIGHT"
        return f"Left: {left}, Right: {right}, Boat: {boat}"

class WolfGoatCabbageSolver:
    def __init__(self, db_path="puzzle.db"):
        self.db_path = db_path
        self.init_database()
        
    def init_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reasoning_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                step_number INTEGER,
                state TEXT,
                action TEXT,
                reasoning TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS solutions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                solution_path TEXT,
                num_steps INTEGER,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()
    
    def log_reasoning(self, step: int, state: State, action: str, reasoning: str):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO reasoning_log (step_number, state, action, reasoning) VALUES (?, ?, ?, ?)",
            (step, str(state), action, reasoning)
        )
        conn.commit()
        conn.close()
    
    def save_solution(self, path: List[Tuple[State, str]]):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        solution_json = json.dumps([(str(s), a) for s, a in path])
        cursor.execute(
            "INSERT INTO solutions (solution_path, num_steps) VALUES (?, ?)",
            (solution_json, len(path))
        )
        conn.commit()
        conn.close()
    
    def is_valid_state(self, state: State) -> Tuple[bool, str]:
        """Check if state is valid using reasoning system."""
        left = state.left_bank
        right = state.right_bank
        
        # Reasoning: Wolf eats goat if they're alone
        if 'wolf' in left and 'goat' in left and 'farmer' not in left:
            return False, "Wolf would eat goat on left bank"
        if 'wolf' in right and 'goat' in right and 'farmer' not in right:
            return False, "Wolf would eat goat on right bank"
        
        # Reasoning: Goat eats cabbage if they're alone
        if 'goat' in left and 'cabbage' in left and 'farmer' not in left:
            return False, "Goat would eat cabbage on left bank"
        if 'goat' in right and 'cabbage' in right and 'farmer' not in right:
            return False, "Goat would eat cabbage on right bank"
        
        return True, "State is safe"
    
    def get_possible_moves(self, state: State) -> List[Tuple[State, str]]:
        """Generate possible moves using reasoning about boat capacity and rules."""
        moves = []
        
        if state.boat_on_left:
            current_bank = state.left_bank
            other_bank = state.right_bank
            direction = "left to right"
        else:
            current_bank = state.right_bank
            other_bank = state.left_bank
            direction = "right to left"
        
        # Reasoning: Farmer must be on the boat
        if 'farmer' not in current_bank:
            return moves
        
        # Reasoning: Farmer can go alone
        new_current = current_bank - {'farmer'}
        new_other = other_bank | {'farmer'}
        new_state = State(
            new_current if state.boat_on_left else new_other,
            new_other if state.boat_on_left else new_current,
            not state.boat_on_left
        )
        valid, reason = self.is_valid_state(new_state)
        if valid:
            moves.append((new_state, f"Farmer alone from {direction}"))
        
        # Reasoning: Farmer can take one item
        for item in current_bank:
            if item == 'farmer':
                continue
            new_current = current_bank - {'farmer', item}
            new_other = other_bank | {'farmer', item}
            new_state = State(
                new_current if state.boat_on_left else new_other,
                new_other if state.boat_on_left else new_current,
                not state.boat_on_left
            )
            valid, reason = self.is_valid_state(new_state)
            if valid:
                moves.append((new_state, f"Farmer with {item} from {direction}"))
        
        return moves
    
    def solve(self) -> List[Tuple[State, str]]:
        """Solve using BFS with reasoning logged to database."""
        initial_state = State(
            frozenset(['farmer', 'wolf', 'goat', 'cabbage']),
            frozenset(),
            True
        )
        goal_state = State(
            frozenset(),
            frozenset(['farmer', 'wolf', 'goat', 'cabbage']),
            False
        )
        
        queue = deque([(initial_state, [])])
        visited = {initial_state}
        
        step = 0
        while queue:
            current_state, path = queue.popleft()
            
            reasoning = f"Exploring state: {current_state}"
            self.log_reasoning(step, current_state, "explore", reasoning)
            step += 1
            
            if current_state == goal_state:
                self.log_reasoning(step, current_state, "goal_reached", "Solution found!")
                self.save_solution(path + [(current_state, "GOAL")])
                return path + [(current_state, "GOAL")]
            
            for next_state, action in self.get_possible_moves(current_state):
                if next_state not in visited:
                    visited.add(next_state)
                    reasoning = f"Valid move: {action}"
                    self.log_reasoning(step, next_state, action, reasoning)
                    queue.append((next_state, path + [(current_state, action)]))
        
        return []

def main():
    print("Wolf, Goat, and Cabbage Puzzle Solver")
    print("=" * 50)
    print("\nInitial state: Farmer, Wolf, Goat, and Cabbage on left bank")
    print("Goal: Move all to right bank safely\n")
    
    solver = WolfGoatCabbageSolver()
    solution = solver.solve()
    
    if solution:
        print("Solution found!\n")
        for i, (state, action) in enumerate(solution):
            print(f"Step {i}: {action}")
            print(f"  {state}")
            print()
        print(f"Total steps: {len(solution)}")
        print(f"\nReasoning log saved to puzzle.db")
    else:
        print("No solution found.")
    
    # Display reasoning from database
    print("\n" + "=" * 50)
    print("Reasoning Log (last 10 entries):")
    print("=" * 50)
    conn = sqlite3.connect("puzzle.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT step_number, action, reasoning FROM reasoning_log ORDER BY id DESC LIMIT 10"
    )
    for row in cursor.fetchall():
        print(f"Step {row[0]}: {row[1]} - {row[2]}")
    conn.close()

if __name__ == "__main__":
    main()
