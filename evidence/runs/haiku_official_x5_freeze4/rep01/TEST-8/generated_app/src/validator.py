from typing import List, Tuple
from src.puzzle_state import PuzzleState, INITIAL_STATE, GOAL_STATE
from src.constraints import validate_state

def replay_moves(initial_state: PuzzleState, moves: Tuple[str, ...]) -> List[PuzzleState]:
    states = [initial_state]
    current_state = initial_state
    
    for move in moves:
        if current_state.boat_location == 'left':
            items = move.split(',')
            new_left = frozenset(current_state.left_bank - set(items))
            new_right = frozenset(current_state.right_bank | set(items))
            current_state = PuzzleState(new_left, new_right, 'right', current_state.moves + (move,))
        else:
            items = move.split(',')
            new_left = frozenset(current_state.left_bank | set(items))
            new_right = frozenset(current_state.right_bank - set(items))
            current_state = PuzzleState(new_left, new_right, 'left', current_state.moves + (move,))
        
        states.append(current_state)
    
    return states

def validate_solution(initial_state: PuzzleState, moves: Tuple[str, ...], goal_state: PuzzleState) -> bool:
    states = replay_moves(initial_state, moves)
    
    for state in states:
        if not validate_state(state):
            return False
    
    if states[-1] != goal_state:
        return False
    
    return True
