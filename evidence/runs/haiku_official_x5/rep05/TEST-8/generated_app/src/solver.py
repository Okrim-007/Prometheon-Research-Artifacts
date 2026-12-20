from collections import deque
from typing import List, Optional, Set, Tuple
from src.puzzle import PuzzleState, Move, Solution, Entity, Side, validate_state, state_to_tuple

class PuzzleSolver:
    def __init__(self):
        self.visited = set()
        self.parent_map = {}
        self.state_map = {}
    
    def find_solution(self, initial_state: PuzzleState, goal_check) -> Optional[Solution]:
        """Find solution using BFS."""
        self.visited = set()
        self.parent_map = {}
        self.state_map = {}
        
        queue = deque([initial_state])
        state_tuple = state_to_tuple(initial_state)
        self.visited.add(state_tuple)
        self.state_map[state_tuple] = initial_state
        
        while queue:
            current_state = queue.popleft()
            
            if goal_check(current_state):
                return self._reconstruct_solution(current_state, initial_state)
            
            for next_state in self.generate_valid_moves(current_state):
                next_tuple = state_to_tuple(next_state)
                
                if next_tuple not in self.visited:
                    self.visited.add(next_tuple)
                    self.state_map[next_tuple] = next_state
                    self.parent_map[next_tuple] = state_to_tuple(current_state)
                    queue.append(next_state)
        
        return None
    
    def generate_valid_moves(self, state: PuzzleState) -> List[PuzzleState]:
        """Generate all valid next states from current state."""
        valid_states = []
        
        if state.boat_side == Side.LEFT:
            current_side = state.left_side
            other_side = state.right_side
            from_side = Side.LEFT
            to_side = Side.RIGHT
        else:
            current_side = state.right_side
            other_side = state.left_side
            from_side = Side.RIGHT
            to_side = Side.LEFT
        
        farmer = next((e for e in current_side if e.entity_type == 'farmer'), None)
        if not farmer:
            return valid_states
        
        other_entities = [e for e in current_side if e.entity_type != 'farmer']
        
        # Try moving farmer alone
        new_current = frozenset(e for e in current_side if e != farmer)
        new_other = frozenset(list(other_side) + [farmer])
        
        if from_side == Side.LEFT:
            new_state = PuzzleState(new_current, new_other, to_side)
        else:
            new_state = PuzzleState(new_other, new_current, to_side)
        
        if validate_state(new_state):
            valid_states.append(new_state)
        
        # Try moving farmer with one other entity
        for entity in other_entities:
            new_current = frozenset(e for e in current_side if e not in [farmer, entity])
            new_other = frozenset(list(other_side) + [farmer, entity])
            
            if from_side == Side.LEFT:
                new_state = PuzzleState(new_current, new_other, to_side)
            else:
                new_state = PuzzleState(new_other, new_current, to_side)
            
            if validate_state(new_state):
                valid_states.append(new_state)
        
        # Try moving farmer with two other entities
        if len(other_entities) >= 2:
            for i in range(len(other_entities)):
                for j in range(i + 1, len(other_entities)):
                    entity1, entity2 = other_entities[i], other_entities[j]
                    new_current = frozenset(e for e in current_side if e not in [farmer, entity1, entity2])
                    new_other = frozenset(list(other_side) + [farmer, entity1, entity2])
                    
                    if from_side == Side.LEFT:
                        new_state = PuzzleState(new_current, new_other, to_side)
                    else:
                        new_state = PuzzleState(new_other, new_current, to_side)
                    
                    if validate_state(new_state):
                        valid_states.append(new_state)
        
        return valid_states
    
    def _reconstruct_solution(self, goal_state: PuzzleState, initial_state: PuzzleState) -> Solution:
        """Reconstruct solution path from goal to initial state."""
        path = []
        current_tuple = state_to_tuple(goal_state)
        
        while current_tuple in self.parent_map:
            parent_tuple = self.parent_map[current_tuple]
            current_state = self.state_map[current_tuple]
            parent_state = self.state_map[parent_tuple]
            
            # Determine which entities moved
            if parent_state.boat_side == Side.LEFT:
                moved = parent_state.left_side - current_state.left_side
                from_side = Side.LEFT
                to_side = Side.RIGHT
            else:
                moved = parent_state.right_side - current_state.right_side
                from_side = Side.RIGHT
                to_side = Side.LEFT
            
            path.append((Move(moved, from_side, to_side), current_state))
            current_tuple = parent_tuple
        
        path.reverse()
        moves = [m[0] for m in path]
        states = [initial_state] + [m[1] for m in path]
        
        return Solution(moves=moves, states=states, step_count=len(moves))

def find_solution(initial_state: PuzzleState, goal_check) -> Optional[Solution]:
    """Find solution helper."""
    solver = PuzzleSolver()
    return solver.find_solution(initial_state, goal_check)

def generate_valid_moves(state: PuzzleState) -> List[PuzzleState]:
    """Generate valid moves helper."""
    solver = PuzzleSolver()
    return solver.generate_valid_moves(state)
