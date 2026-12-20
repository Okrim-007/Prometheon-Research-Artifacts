from collections import deque
from typing import List, Optional, Set, Tuple
from src.puzzle import PuzzleState, Move, Solution, Side, apply_constraints

class PuzzleSolver:
    def __init__(self):
        self.visited_states: Set[PuzzleState] = set()
        self.state_map = {}
        self.state_counter = 0

    def find_solution(self, initial_state: PuzzleState, goal_check) -> Optional[Solution]:
        self.visited_states.clear()
        self.state_map.clear()
        self.state_counter = 0
        
        initial_state.state_id = self.state_counter
        self.state_map[self.state_counter] = initial_state
        self.state_counter += 1
        
        queue = deque([initial_state])
        self.visited_states.add(initial_state)
        
        while queue:
            current_state = queue.popleft()
            
            if goal_check(current_state):
                return self._reconstruct_solution(initial_state, current_state)
            
            valid_moves = self.generate_valid_moves(current_state)
            
            for move in valid_moves:
                next_state = move[0]
                
                if next_state not in self.visited_states:
                    next_state.state_id = self.state_counter
                    next_state.parent_state_id = current_state.state_id
                    next_state.move_description = move[1]
                    self.state_map[self.state_counter] = next_state
                    self.state_counter += 1
                    
                    self.visited_states.add(next_state)
                    queue.append(next_state)
        
        return None

    def generate_valid_moves(self, state: PuzzleState) -> List[Tuple[PuzzleState, str]]:
        valid_moves = []
        
        if state.boat_location == Side.LEFT:
            current_side = state.left_side
            other_side = state.right_side
            next_location = Side.RIGHT
        else:
            current_side = state.right_side
            other_side = state.left_side
            next_location = Side.LEFT
        
        if 'farmer' not in current_side:
            return valid_moves
        
        entities_to_move = list(current_side)
        
        for i in range(len(entities_to_move)):
            for j in range(i + 1, len(entities_to_move) + 1):
                subset = entities_to_move[i:j]
                
                if 'farmer' not in subset:
                    continue
                
                if len(subset) > 2:
                    continue
                
                new_state = self._apply_move(state, subset, next_location)
                
                if new_state and apply_constraints(new_state):
                    description = f"Move {', '.join(subset)} to {'right' if next_location == Side.RIGHT else 'left'}"
                    valid_moves.append((new_state, description))
        
        return valid_moves

    def _apply_move(self, state: PuzzleState, entities: List[str], destination: Side) -> Optional[PuzzleState]:
        new_left = state.left_side.copy()
        new_right = state.right_side.copy()
        
        for entity in entities:
            if destination == Side.RIGHT:
                if entity in new_left:
                    new_left.remove(entity)
                    new_right.add(entity)
                else:
                    return None
            else:
                if entity in new_right:
                    new_right.remove(entity)
                    new_left.add(entity)
                else:
                    return None
        
        new_state = PuzzleState(
            left_side=new_left,
            right_side=new_right,
            boat_location=destination
        )
        return new_state

    def _reconstruct_solution(self, initial_state: PuzzleState, goal_state: PuzzleState) -> Solution:
        moves = []
        states = []
        current = goal_state
        
        while current.parent_state_id != -1:
            parent = self.state_map[current.parent_state_id]
            states.append(current)
            
            move = Move(
                from_state_id=parent.state_id,
                to_state_id=current.state_id,
                entities_moved=[],
                description=current.move_description
            )
            moves.append(move)
            current = parent
        
        states.append(initial_state)
        moves.reverse()
        states.reverse()
        
        solution = Solution(
            initial_state_id=initial_state.state_id,
            goal_state_id=goal_state.state_id,
            moves=moves,
            states=states
        )
        return solution

def find_solution(initial_state: PuzzleState, goal_check) -> Optional[Solution]:
    solver = PuzzleSolver()
    return solver.find_solution(initial_state, goal_check)

def generate_valid_moves(state: PuzzleState) -> List[Tuple[PuzzleState, str]]:
    solver = PuzzleSolver()
    return solver.generate_valid_moves(state)
