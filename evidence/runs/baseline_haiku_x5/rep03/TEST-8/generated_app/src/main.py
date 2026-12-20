import sqlite3
import json
from collections import deque
from typing import Set, Tuple, List

class WolfGoatCabbagePuzzle:
    def __init__(self):
        self.db = sqlite3.connect(':memory:')
        self.cursor = self.db.cursor()
        self.init_db()
        
    def init_db(self):
        self.cursor.execute('''
            CREATE TABLE states (
                id INTEGER PRIMARY KEY,
                state TEXT UNIQUE,
                parent_state TEXT,
                action TEXT,
                visited INTEGER DEFAULT 0
            )
        ''')
        self.db.commit()
    
    def state_to_string(self, left: Set[str], right: Set[str], boat: str) -> str:
        left_sorted = tuple(sorted(left))
        right_sorted = tuple(sorted(right))
        return json.dumps({"left": left_sorted, "right": right_sorted, "boat": boat})
    
    def string_to_state(self, state_str: str) -> Tuple[Set[str], Set[str], str]:
        data = json.loads(state_str)
        return set(data["left"]), set(data["right"]), data["boat"]
    
    def is_valid_state(self, left: Set[str], right: Set[str]) -> bool:
        if "wolf" in left and "goat" in left and "cabbage" not in left:
            return False
        if "wolf" in right and "goat" in right and "cabbage" not in right:
            return False
        if "goat" in left and "cabbage" in left and "wolf" not in left:
            return False
        if "goat" in right and "cabbage" in right and "wolf" not in right:
            return False
        return True
    
    def get_next_states(self, left: Set[str], right: Set[str], boat: str) -> List[Tuple[Set[str], Set[str], str, str]]:
        next_states = []
        
        if boat == "left":
            current = left
            other = right
            next_boat = "right"
        else:
            current = right
            other = left
            next_boat = "left"
        
        items = list(current)
        
        for item in items:
            new_current = current - {item}
            new_other = other | {item}
            
            if boat == "left":
                new_left, new_right = new_current, new_other
            else:
                new_left, new_right = new_other, new_current
            
            if self.is_valid_state(new_left, new_right):
                action = f"Move {item} from {boat} to {next_boat}"
                next_states.append((new_left, new_right, next_boat, action))
        
        for item1 in items:
            for item2 in items:
                if item1 < item2:
                    new_current = current - {item1, item2}
                    new_other = other | {item1, item2}
                    
                    if boat == "left":
                        new_left, new_right = new_current, new_other
                    else:
                        new_left, new_right = new_other, new_current
                    
                    if self.is_valid_state(new_left, new_right):
                        action = f"Move {item1} and {item2} from {boat} to {next_boat}"
                        next_states.append((new_left, new_right, next_boat, action))
        
        return next_states
    
    def solve(self) -> List[str]:
        initial_left = {"wolf", "goat", "cabbage"}
        initial_right = set()
        initial_boat = "left"
        initial_state = self.state_to_string(initial_left, initial_right, initial_boat)
        
        goal_left = set()
        goal_right = {"wolf", "goat", "cabbage"}
        goal_state = self.state_to_string(goal_left, goal_right, "right")
        
        self.cursor.execute('INSERT INTO states (state, parent_state, action) VALUES (?, ?, ?)',
                           (initial_state, None, None))
        self.db.commit()
        
        queue = deque([(initial_state, [])])
        visited = {initial_state}
        
        while queue:
            current_state, path = queue.popleft()
            
            if current_state == goal_state:
                return path
            
            left, right, boat = self.string_to_state(current_state)
            next_states = self.get_next_states(left, right, boat)
            
            for new_left, new_right, new_boat, action in next_states:
                new_state = self.state_to_string(new_left, new_right, new_boat)
                
                if new_state not in visited:
                    visited.add(new_state)
                    self.cursor.execute('INSERT INTO states (state, parent_state, action) VALUES (?, ?, ?)',
                                       (new_state, current_state, action))
                    self.db.commit()
                    queue.append((new_state, path + [action]))
        
        return []
    
    def close(self):
        self.db.close()

def main():
    puzzle = WolfGoatCabbagePuzzle()
    solution = puzzle.solve()
    
    print("Wolf, Goat, and Cabbage Puzzle Solution")
    print("="*50)
    print("Initial state: Wolf, Goat, Cabbage on LEFT | RIGHT empty")
    print("Goal state: LEFT empty | Wolf, Goat, Cabbage on RIGHT")
    print("="*50)
    
    if solution:
        print(f"\nSolution found in {len(solution)} moves:\n")
        for i, action in enumerate(solution, 1):
            print(f"{i}. {action}")
    else:
        print("No solution found.")
    
    puzzle.close()

if __name__ == "__main__":
    main()
