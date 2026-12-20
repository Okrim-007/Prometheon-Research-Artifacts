from collections import deque
from typing import List, Optional, Set, Tuple
from src.puzzle_state import PuzzleState, INITIAL_STATE, GOAL_STATE
from src.constraints import validate_state
from src.database import Database

def generate_moves(state: PuzzleState) -> List[Tuple[PuzzleState, str]]:
    moves = []
    
    if state.boat_location == 'left':
        items_to_move = state.left_bank
        source_bank = state.left_bank
        dest_bank = state.right_bank
        new_boat_location = 'right'
    else:
        items_to_move = state.right_bank
        source_bank = state.right_bank
        dest_bank = state.left_bank
        new_boat_location = 'left'
    
    items_list = list(items_to_move)
    
    for item in items_list:
        new_source = frozenset(source_bank - {item})
        new_dest = frozenset(dest_bank | {item})
        
        if state.boat_location == 'left':
            new_state = PuzzleState(new_source, new_dest, new_boat_location, state.moves + (item,))
        else:
            new_state = PuzzleState(new_dest, new_source, new_boat_location, state.moves + (item,))
        
        moves.append((new_state, item))
    
    for i, item1 in enumerate(items_list):
        for item2 in items_list[i+1:]:
            new_source = frozenset(source_bank - {item1, item2})
            new_dest = frozenset(dest_bank | {item1, item2})
            
            if state.boat_location == 'left':
                new_state = PuzzleState(new_source, new_dest, new_boat_location, state.moves + (f"{item1},{item2}",))
            else:
                new_state = PuzzleState(new_dest, new_source, new_boat_location, state.moves + (f"{item1},{item2}",))
            
            moves.append((new_state, f"{item1},{item2}"))
    
    return moves

def is_valid_move(state: PuzzleState) -> bool:
    return validate_state(state)

def solve_puzzle(initial_state: PuzzleState = INITIAL_STATE, goal_state: PuzzleState = GOAL_STATE, db: Optional[Database] = None) -> Optional[PuzzleState]:
    visited: Set[str] = set()
    queue = deque([initial_state])
    visited.add(initial_state.state_hash())
    
    if db:
        db.insert_state(initial_state.state_hash(), str(sorted(initial_state.left_bank)), str(sorted(initial_state.right_bank)), initial_state.boat_location)
    
    while queue:
        current_state = queue.popleft()
        
        if current_state == goal_state:
            return current_state
        
        possible_moves = generate_moves(current_state)
        
        for next_state, item in possible_moves:
            if is_valid_move(next_state):
                state_hash = next_state.state_hash()
                
                if state_hash not in visited:
                    visited.add(state_hash)
                    queue.append(next_state)
                    
                    if db:
                        db.insert_state(state_hash, str(sorted(next_state.left_bank)), str(sorted(next_state.right_bank)), next_state.boat_location)
                        db.insert_move(current_state.state_hash(), state_hash, item)
    
    return None
