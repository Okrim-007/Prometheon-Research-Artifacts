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
        self.init_database()
        
    def init_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS solutions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                initial_state TEXT,
                goal_state TEXT,
                solution_path TEXT,
                num_steps INTEGER,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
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
        conn.commit()
        conn.close()
    
    def is_valid_state(self, state: State) -> bool:
        """Check if state is valid (no unsafe combinations)"""
        for bank in [state.left_bank, state.right_bank]:
            if 'goat' in bank:
                if ('wolf' in bank or 'cabbage' in bank) and 'farmer' not in bank:
                    return False
        return True
    
    def get_possible_moves(self, state: State) -> List[Tuple[State, str]]:
        """Generate all possible next states from current state"""
        moves = []
        
        if state.boat_on_left:
            current_bank = state.left_bank
            other_bank = state.right_bank
            direction = "left to right"
        else:
            current_bank = state.right_bank
            other_bank = state.left_bank
            direction = "right to left"
        
        if 'farmer' not in current_bank:
            return moves
        
        items = list(current_bank - {'farmer'})
        
        # Farmer alone
        new_current = current_bank - {'farmer'}
        new_other = other_bank | {'farmer'}
        new_state = State(
            left_bank=new_current if state.boat_on_left else new_other,
            right_bank=new_other if state.boat_on_left else new_current,
            boat_on_left=not state.boat_on_left
        )
        if self.is_valid_state(new_state):
            moves.append((new_state, f"Farmer alone from {direction}"))
        
        # Farmer with one item
        for item in items:
            new_current = current_bank - {'farmer', item}
            new_other = other_bank | {'farmer', item}
            new_state = State(
                left_bank=new_current if state.boat_on_left else new_other,
                right_bank=new_other if state.boat_on_left else new_current,
                boat_on_left=not state.boat_on_left
            )
            if self.is_valid_state(new_state):
                moves.append((new_state, f"Farmer with {item} from {direction}"))
        
        return moves
    
    def reason_about_move(self, state: State, action: str, step: int) -> str:
        """External reasoning system - analyzes why a move is made"""
        reasoning = f"Step {step}: {action}\n"
        reasoning += f"Current state: {state}\n"
        
        # Analyze the state
        if state.left_bank == frozenset():
            reasoning += "All items successfully moved to right bank. Goal achieved!"
        elif 'wolf' in state.left_bank and 'goat' in state.left_bank and 'farmer' not in state.left_bank:
            reasoning += "UNSAFE: Wolf would eat goat on left bank"
        elif 'goat' in state.left_bank and 'cabbage' in state.left_bank and 'farmer' not in state.left_bank:
            reasoning += "UNSAFE: Goat would eat cabbage on left bank"
        elif 'wolf' in state.right_bank and 'goat' in state.right_bank and 'farmer' not in state.right_bank:
            reasoning += "UNSAFE: Wolf would eat goat on right bank"
        elif 'goat' in state.right_bank and 'cabbage' in state.right_bank and 'farmer' not in state.right_bank:
            reasoning += "UNSAFE: Goat would eat cabbage on right bank"
        else:
            reasoning += "State is safe. Continue solving."
        
        return reasoning
    
    def log_reasoning(self, step: int, state: State, action: str, reasoning: str):
        """Log reasoning to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO reasoning_log (step_number, state, action, reasoning)
            VALUES (?, ?, ?, ?)
        ''', (step, str(state), action, reasoning))
        conn.commit()
        conn.close()
    
    def solve(self) -> Optional[List[Tuple[State, str]]]:
        """Solve the puzzle using BFS with external reasoning"""
        initial_state = State(
            left_bank=frozenset(['farmer', 'wolf', 'goat', 'cabbage']),
            right_bank=frozenset(),
            boat_on_left=True
        )
        
        goal_state = State(
            left_bank=frozenset(),
            right_bank=frozenset(['farmer', 'wolf', 'goat', 'cabbage']),
            boat_on_left=False
        )
        
        queue = deque([(initial_state, [])])
        visited = {initial_state}
        
        while queue:
            current_state, path = queue.popleft()
            
            if current_state == goal_state:
                # Log solution to database
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO solutions (initial_state, goal_state, solution_path, num_steps)
                    VALUES (?, ?, ?, ?)
                ''', (str(initial_state), str(goal_state), json.dumps([str(s) for s, a in path]), len(path)))
                conn.commit()
                conn.close()
                return path
            
            for next_state, action in self.get_possible_moves(current_state):
                if next_state not in visited:
                    visited.add(next_state)
                    new_path = path + [(next_state, action)]
                    
                    # External reasoning system analyzes this move
                    reasoning = self.reason_about_move(next_state, action, len(new_path))
                    self.log_reasoning(len(new_path), next_state, action, reasoning)
                    
                    queue.append((next_state, new_path))
        
        return None
    
    def display_solution(self, solution: List[Tuple[State, str]]):
        """Display the solution with reasoning"""
        print("\n" + "="*70)
        print("WOLF-GOAT-CABBAGE PUZZLE SOLUTION")
        print("="*70)
        print("\nInitial State:")
        print("Left Bank: [farmer, wolf, goat, cabbage]")
        print("Right Bank: []")
        print("Boat: LEFT\n")
        
        for i, (state, action) in enumerate(solution, 1):
            print(f"\nStep {i}: {action}")
            print(f"  {state}")
            
            # Retrieve reasoning from database
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('''
                SELECT reasoning FROM reasoning_log 
                WHERE step_number = ? 
                ORDER BY id DESC LIMIT 1
            ''', (i,))
            result = cursor.fetchone()
            conn.close()
            
            if result:
                print(f"  Reasoning: {result[0].split('State is')[0].strip()}")
        
        print("\n" + "="*70)
        print(f"Puzzle solved in {len(solution)} steps!")
        print("="*70)

def main():
    solver = WolfGoatCabbageSolver()
    
    print("Solving Wolf-Goat-Cabbage Puzzle...")
    print("Using external reasoning system to analyze each move.\n")
    
    solution = solver.solve()
    
    if solution:
        solver.display_solution(solution)
    else:
        print("No solution found!")
    
    print("\nReasoning logs and solution saved to puzzle.db")

if __name__ == "__main__":
    main()
