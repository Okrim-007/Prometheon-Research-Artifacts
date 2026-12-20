from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime
from src.puzzle_state import PuzzleState, Move, is_goal_state, generate_valid_moves, validate_move
from src.reasoning_client import query_reasoning_system

@dataclass
class SolutionPath:
    moves: List[Move]
    final_state: PuzzleState
    success: bool

def apply_move(state: PuzzleState, move: Move) -> PuzzleState:
    new_state = state.copy()
    
    from_bank_set = new_state.left_bank if move.from_bank == 'left' else new_state.right_bank
    to_bank_set = new_state.left_bank if move.to_bank == 'left' else new_state.right_bank
    
    from_bank_set.remove('farmer')
    to_bank_set.add('farmer')
    
    if move.passenger is not None:
        from_bank_set.remove(move.passenger)
        to_bank_set.add(move.passenger)
    
    new_state.boat_position = move.to_bank
    
    return new_state

def solve_puzzle(initial_state: PuzzleState, reasoning_url: str, max_iterations: int) -> SolutionPath:
    current_state = initial_state
    moves_taken = []
    visited_states = set()
    
    for iteration in range(max_iterations):
        if is_goal_state(current_state):
            return SolutionPath(
                moves=moves_taken,
                final_state=current_state,
                success=True
            )
        
        state_signature = (
            frozenset(current_state.left_bank),
            frozenset(current_state.right_bank),
            current_state.boat_position
        )
        
        if state_signature in visited_states:
            break
        
        visited_states.add(state_signature)
        
        valid_moves = generate_valid_moves(current_state)
        
        if not valid_moves:
            break
        
        response = query_reasoning_system(reasoning_url, current_state, valid_moves)
        
        if response.recommended_move is None:
            if valid_moves:
                chosen_move = valid_moves[0]
            else:
                break
        else:
            chosen_move = Move(
                passenger=response.recommended_move.get('passenger'),
                from_bank=response.recommended_move['from_bank'],
                to_bank=response.recommended_move['to_bank'],
                timestamp=datetime.now().isoformat()
            )
            
            if not validate_move(current_state, chosen_move):
                if valid_moves:
                    chosen_move = valid_moves[0]
                else:
                    break
        
        current_state = apply_move(current_state, chosen_move)
        moves_taken.append(chosen_move)
    
    return SolutionPath(
        moves=moves_taken,
        final_state=current_state,
        success=is_goal_state(current_state)
    )
