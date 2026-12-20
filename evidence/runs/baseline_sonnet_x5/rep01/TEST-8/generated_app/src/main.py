import sqlite3
import json
from typing import List, Tuple, Set, Optional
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
    def __init__(self, db_path: str = "puzzle.db"):
        self.db_path = db_path
        self.items = frozenset(['wolf', 'goat', 'cabbage'])
        self.init_database()
    
    def init_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS solutions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                initial_state TEXT,
                final_state TEXT,
                solution_path TEXT,
                steps INTEGER,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()
    
    def is_valid_state(self, state: State) -> bool:
        """Check if state is valid (no unsafe combinations)"""
        for bank in [state.left_bank, state.right_bank]:
            if 'goat' in bank:
                if ('wolf' in bank or 'cabbage' in bank) and len(bank) > 1:
                    if state.boat_on_left and bank == state.left_bank:
                        continue
                    if not state.boat_on_left and bank == state.right_bank:
                        continue
                    if 'wolf' in bank and 'goat' in bank:
                        return False
                    if 'goat' in bank and 'cabbage' in bank:
                        return False
        return True
    
    def get_possible_moves(self, state: State) -> List[Tuple[State, str]]:
        """Generate all possible next states from current state"""
        moves = []
        current_bank = state.left_bank if state.boat_on_left else state.right_bank
        
        # Farmer crosses alone
        new_left = state.left_bank
        new_right = state.right_bank
        new_boat = not state.boat_on_left
        new_state = State(new_left, new_right, new_boat)
        if self.is_valid_state(new_state):
            moves.append((new_state, "farmer alone"))
        
        # Farmer takes one item
        for item in current_bank:
            if state.boat_on_left:
                new_left = state.left_bank - {item}
                new_right = state.right_bank | {item}
            else:
                new_left = state.left_bank | {item}
                new_right = state.right_bank - {item}
            
            new_state = State(new_left, new_right, not state.boat_on_left)
            if self.is_valid_state(new_state):
                moves.append((new_state, f"farmer with {item}"))
        
        return moves
    
    def solve(self) -> Optional[List[Tuple[State, str]]]:
        """Solve the puzzle using BFS"""
        initial_state = State(self.items, frozenset(), True)
        goal_state = State(frozenset(), self.items, False)
        
        if initial_state == goal_state:
            return [(initial_state, "start")]
        
        queue = deque([(initial_state, [(initial_state, "start")])])
        visited = {initial_state}
        
        while queue:
            current_state, path = queue.popleft()
            
            for next_state, move in self.get_possible_moves(current_state):
                if next_state in visited:
                    continue
                
                visited.add(next_state)
                new_path = path + [(next_state, move)]
                
                if next_state == goal_state:
                    return new_path
                
                queue.append((next_state, new_path))
        
        return None
    
    def save_solution(self, solution: List[Tuple[State, str]]):
        """Save solution to database"""
        if not solution:
            return
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        initial = str(solution[0][0])
        final = str(solution[-1][0])
        path = json.dumps([{"state": str(s), "move": m} for s, m in solution])
        steps = len(solution) - 1
        
        cursor.execute('''
            INSERT INTO solutions (initial_state, final_state, solution_path, steps)
            VALUES (?, ?, ?, ?)
        ''', (initial, final, path, steps))
        
        conn.commit()
        conn.close()
    
    def display_solution(self, solution: List[Tuple[State, str]]):
        """Display the solution steps"""
        print("\n" + "="*70)
        print("WOLF, GOAT, AND CABBAGE PUZZLE SOLUTION")
        print("="*70)
        print("\nObjective: Move wolf, goat, and cabbage from left to right bank.")
        print("Constraint: Goat cannot be left alone with wolf or cabbage.\n")
        
        for i, (state, move) in enumerate(solution):
            print(f"Step {i}: {move}")
            print(f"  {state}")
            print()
        
        print(f"Solution found in {len(solution) - 1} moves!")
        print("="*70 + "\n")

def main():
    solver = WolfGoatCabbageSolver()
    
    print("Solving the Wolf, Goat, and Cabbage puzzle...\n")
    
    solution = solver.solve()
    
    if solution:
        solver.display_solution(solution)
        solver.save_solution(solution)
        print("Solution saved to database: puzzle.db")
    else:
        print("No solution found!")

if __name__ == "__main__":
    main()
