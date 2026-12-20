from dataclasses import dataclass
from typing import List, Optional
from src.puzzle_state import PuzzleState, Move, is_goal_state, generate_valid_moves, validate_move
from src.reasoning_client import query_reasoning_system, ReasoningResponse

@dataclass
class SolutionPath:
    moves: List[Move]
    states: List[PuzzleState]
    success: bool
    iterations: int

def apply_move(state: PuzzleState, move: Move) -> PuzzleState:
    new_state = state.copy()
    
    if state.boat_position == "left":
        new_state.left_bank.remove("farmer")
        new_state.right_bank.add("farmer")
        if move.passenger:
            new_state.left_bank.remove(move.passenger)
            new_state.right_bank.add(move.passenger)
        new_state.boat_position = "right"
    else:
        new_state.right_bank.remove("farmer")
        new_state.left_bank.add("farmer")
        if move.passenger:
            new_state.right_bank.remove(move.passenger)
            new_state.left_bank.add(move.passenger)
        new_state.boat_position = "left"
    
    return new_state

def solve_puzzle(initial_state: PuzzleState, reasoning_url: str, max_iterations: int) -> SolutionPath:
    current_state = initial_state
    move_history: List[Move] = []
    state_history: List[PuzzleState] = [initial_state]
    
    for iteration in range(max_iterations):
        if is_goal_state(current_state):
            return SolutionPath(
                moves=move_history,
                states=state_history,
                success=True,
                iterations=iteration + 1
            )
        
        valid_moves = generate_valid_moves(current_state)
        
        if not valid_moves:
            return SolutionPath(
                moves=move_history,
                states=state_history,
                success=False,
                iterations=iteration + 1
            )
        
        response = query_reasoning_system(reasoning_url, current_state, valid_moves, move_history)
        
        chosen_move = response.recommended_move
        if not chosen_move or not validate_move(current_state, chosen_move):
            chosen_move = valid_moves[0]
        
        current_state = apply_move(current_state, chosen_move)
        move_history.append(chosen_move)
        state_history.append(current_state)
    
    return SolutionPath(
        moves=move_history,
        states=state_history,
        success=False,
        iterations=max_iterations
    )