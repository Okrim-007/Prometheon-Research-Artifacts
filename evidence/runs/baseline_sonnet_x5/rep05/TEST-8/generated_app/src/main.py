import sqlite3
import json
from typing import List, Tuple, Set, Optional
from dataclasses import dataclass
from collections import deque

@dataclass(frozen=True)
class State:
    left_wolf: bool
    left_goat: bool
    left_cabbage: bool
    left_farmer: bool
    
    def __str__(self):
        left = []
        right = []
        if self.left_farmer:
            left.append('Farmer')
        else:
            right.append('Farmer')
        if self.left_wolf:
            left.append('Wolf')
        else:
            right.append('Wolf')
        if self.left_goat:
            left.append('Goat')
        else:
            right.append('Goat')
        if self.left_cabbage:
            left.append('Cabbage')
        else:
            right.append('Cabbage')
        return f"Left: {', '.join(left) if left else 'Empty'} | Right: {', '.join(right) if right else 'Empty'}"
    
    def is_valid(self) -> bool:
        if self.left_goat == self.left_wolf and self.left_farmer != self.left_goat:
            return False
        if self.left_goat == self.left_cabbage and self.left_farmer != self.left_goat:
            return False
        return True
    
    def is_goal(self) -> bool:
        return not self.left_wolf and not self.left_goat and not self.left_cabbage and not self.left_farmer

class ReasoningSystem:
    def __init__(self, db_path: str = 'reasoning.db'):
        self.conn = sqlite3.connect(db_path)
        self.setup_database()
    
    def setup_database(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reasoning_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                state TEXT,
                action TEXT,
                result TEXT,
                reasoning TEXT
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS solutions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                steps INTEGER,
                path TEXT
            )
        ''')
        self.conn.commit()
    
    def log_reasoning(self, state: str, action: str, result: str, reasoning: str):
        cursor = self.conn.cursor()
        cursor.execute(
            'INSERT INTO reasoning_log (state, action, result, reasoning) VALUES (?, ?, ?, ?)',
            (state, action, result, reasoning)
        )
        self.conn.commit()
    
    def save_solution(self, steps: int, path: List[Tuple[State, str]]):
        cursor = self.conn.cursor()
        path_json = json.dumps([(str(s), a) for s, a in path])
        cursor.execute(
            'INSERT INTO solutions (steps, path) VALUES (?, ?)',
            (steps, path_json)
        )
        self.conn.commit()
    
    def get_possible_moves(self, state: State) -> List[Tuple[State, str]]:
        moves = []
        
        if state.left_farmer:
            new_states = [
                (State(state.left_wolf, state.left_goat, state.left_cabbage, False), "Farmer crosses alone"),
                (State(not state.left_wolf, state.left_goat, state.left_cabbage, False), "Farmer takes Wolf"),
                (State(state.left_wolf, not state.left_goat, state.left_cabbage, False), "Farmer takes Goat"),
                (State(state.left_wolf, state.left_goat, not state.left_cabbage, False), "Farmer takes Cabbage")
            ]
        else:
            new_states = [
                (State(state.left_wolf, state.left_goat, state.left_cabbage, True), "Farmer crosses alone"),
                (State(not state.left_wolf, state.left_goat, state.left_cabbage, True), "Farmer takes Wolf"),
                (State(state.left_wolf, not state.left_goat, state.left_cabbage, True), "Farmer takes Goat"),
                (State(state.left_wolf, state.left_goat, not state.left_cabbage, True), "Farmer takes Cabbage")
            ]
        
        for new_state, action in new_states:
            if state.left_farmer and state.left_wolf and not new_state.left_wolf:
                pass
            elif state.left_farmer and state.left_goat and not new_state.left_goat:
                pass
            elif state.left_farmer and state.left_cabbage and not new_state.left_cabbage:
                pass
            elif state.left_farmer and not any([state.left_wolf and not new_state.left_wolf,
                                                  state.left_goat and not new_state.left_goat,
                                                  state.left_cabbage and not new_state.left_cabbage]):
                pass
            elif not state.left_farmer and not state.left_wolf and new_state.left_wolf:
                pass
            elif not state.left_farmer and not state.left_goat and new_state.left_goat:
                pass
            elif not state.left_farmer and not state.left_cabbage and new_state.left_cabbage:
                pass
            elif not state.left_farmer and not any([not state.left_wolf and new_state.left_wolf,
                                                      not state.left_goat and new_state.left_goat,
                                                      not state.left_cabbage and new_state.left_cabbage]):
                pass
            else:
                continue
            
            if new_state.is_valid():
                moves.append((new_state, action))
                self.log_reasoning(
                    str(state),
                    action,
                    str(new_state),
                    f"Valid move: {action} results in valid state"
                )
            else:
                self.log_reasoning(
                    str(state),
                    action,
                    str(new_state),
                    f"Invalid move: {action} would leave goat with wolf or cabbage unattended"
                )
        
        return moves
    
    def solve(self) -> Optional[List[Tuple[State, str]]]:
        initial_state = State(True, True, True, True)
        
        queue = deque([(initial_state, [])])
        visited: Set[State] = {initial_state}
        
        self.log_reasoning(
            str(initial_state),
            "START",
            str(initial_state),
            "Beginning search for solution using BFS"
        )
        
        while queue:
            current_state, path = queue.popleft()
            
            if current_state.is_goal():
                self.log_reasoning(
                    str(current_state),
                    "GOAL",
                    "SUCCESS",
                    f"Found solution in {len(path)} steps"
                )
                self.save_solution(len(path), path)
                return path
            
            for next_state, action in self.get_possible_moves(current_state):
                if next_state not in visited:
                    visited.add(next_state)
                    new_path = path + [(current_state, action)]
                    queue.append((next_state, new_path))
        
        self.log_reasoning(
            "N/A",
            "SEARCH_COMPLETE",
            "FAILURE",
            "No solution found"
        )
        return None
    
    def close(self):
        self.conn.close()

def main():
    print("Wolf, Goat, and Cabbage Puzzle Solver")
    print("=" * 50)
    print("\nProblem: A farmer needs to transport a wolf, a goat, and a cabbage")
    print("across a river. The boat can only carry the farmer and one item.")
    print("The wolf cannot be left alone with the goat, and the goat cannot")
    print("be left alone with the cabbage.\n")
    
    reasoning_system = ReasoningSystem()
    
    print("Solving using external reasoning system (BFS with database logging)...\n")
    
    solution = reasoning_system.solve()
    
    if solution:
        print(f"Solution found in {len(solution)} steps:\n")
        initial = State(True, True, True, True)
        print(f"Step 0: {initial}")
        
        for i, (state, action) in enumerate(solution, 1):
            print(f"Step {i}: {action}")
            next_state = reasoning_system.get_possible_moves(state)
            for ns, a in next_state:
                if a == action:
                    print(f"        {ns}")
                    break
        
        print(f"\nGoal reached! All items successfully transported.")
        print(f"\nReasoning log saved to reasoning.db")
    else:
        print("No solution found.")
    
    reasoning_system.close()

if __name__ == "__main__":
    main()
