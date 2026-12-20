"""Main puzzle solving orchestration loop."""
from dataclasses import dataclass
import json
from datetime import datetime
from src.puzzle_state import PuzzleState, Move
from src.move_generator import generate_valid_moves
from src.external_reasoner import query_reasoner
from src.database import get_connection, persist_move
from src.config import MAX_ITERATIONS


@dataclass
class Solution:
    """Represents a solution to the puzzle."""
    success: bool
    moves: list[tuple[PuzzleState, Move, PuzzleState]]
    iterations: int
    message: str


def apply_move(state: PuzzleState, move: Move) -> PuzzleState:
    """Apply a move to a state and return the new state."""
    target_bank = move.to_bank
    
    new_farmer = target_bank
    new_wolf = target_bank if move.passenger == "wolf" else state.wolf
    new_goat = target_bank if move.passenger == "goat" else state.goat
    new_cabbage = target_bank if move.passenger == "cabbage" else state.cabbage
    
    return PuzzleState(
        farmer=new_farmer,
        wolf=new_wolf,
        goat=new_goat,
        cabbage=new_cabbage
    )


def is_goal_state(state: PuzzleState) -> bool:
    """Check if the puzzle is solved."""
    return (state.farmer == "right" and 
            state.wolf == "right" and 
            state.goat == "right" and 
            state.cabbage == "right")


def solve_puzzle(initial_state: PuzzleState, use_reasoner: bool = True) -> Solution:
    """Solve the puzzle using the external reasoner or simple heuristic."""
    # Create a new run in the database
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO puzzle_runs (start_time, success, iterations)
        VALUES (?, 0, 0)
    """, (datetime.now().isoformat(),))
    run_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    current_state = initial_state
    history = [current_state]
    move_history = []
    visited_states = {current_state}
    
    for iteration in range(MAX_ITERATIONS):
        if is_goal_state(current_state):
            # Update run as successful
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE puzzle_runs
                SET end_time = ?, success = 1, iterations = ?
                WHERE id = ?
            """, (datetime.now().isoformat(), iteration, run_id))
            
            # Store solution trace
            trace = [{
                "state": {"farmer": s.farmer, "wolf": s.wolf, "goat": s.goat, "cabbage": s.cabbage},
                "move": str(m) if m else "initial"
            } for s, m, _ in move_history]
            
            cursor.execute("""
                INSERT INTO solution_traces (run_id, full_trace, timestamp)
                VALUES (?, ?, ?)
            """, (run_id, json.dumps(trace), datetime.now().isoformat()))
            
            conn.commit()
            conn.close()
            
            return Solution(
                success=True,
                moves=move_history,
                iterations=iteration,
                message="Puzzle solved successfully!"
            )
        
        valid_moves = generate_valid_moves(current_state)
        
        if not valid_moves:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE puzzle_runs
                SET end_time = ?, iterations = ?
                WHERE id = ?
            """, (datetime.now().isoformat(), iteration, run_id))
            conn.commit()
            conn.close()
            
            return Solution(
                success=False,
                moves=move_history,
                iterations=iteration,
                message="No valid moves available"
            )
        
        # Filter out moves that lead to visited states
        unvisited_moves = []
        for move in valid_moves:
            next_state = apply_move(current_state, move)
            if next_state not in visited_states:
                unvisited_moves.append(move)
        
        if not unvisited_moves:
            # Backtrack or fail
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE puzzle_runs
                SET end_time = ?, iterations = ?
                WHERE id = ?
            """, (datetime.now().isoformat(), iteration, run_id))
            conn.commit()
            conn.close()
            
            return Solution(
                success=False,
                moves=move_history,
                iterations=iteration,
                message="All moves lead to visited states"
            )
        
        # Select move
        if use_reasoner:
            move_idx = query_reasoner(current_state, unvisited_moves, history)
            if move_idx is None:
                move_idx = 0  # Fallback to first move
        else:
            move_idx = 0  # Simple heuristic: take first valid unvisited move
        
        selected_move = unvisited_moves[move_idx]
        next_state = apply_move(current_state, selected_move)
        
        # Persist the move
        persist_move(run_id, iteration, current_state, selected_move, next_state)
        
        move_history.append((current_state, selected_move, next_state))
        visited_states.add(next_state)
        history.append(next_state)
        current_state = next_state
    
    # Max iterations reached
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE puzzle_runs
        SET end_time = ?, iterations = ?
        WHERE id = ?
    """, (datetime.now().isoformat(), MAX_ITERATIONS, run_id))
    conn.commit()
    conn.close()
    
    return Solution(
        success=False,
        moves=move_history,
        iterations=MAX_ITERATIONS,
        message=f"Max iterations ({MAX_ITERATIONS}) reached"
    )
