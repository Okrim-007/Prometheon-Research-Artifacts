"""Main puzzle solving orchestration logic."""
import json
from dataclasses import dataclass
from typing import List, Optional
from src.puzzle_state import PuzzleState, Move, validate_state
from src.move_generator import generate_valid_moves
from src.external_reasoner import query_reasoner
from src.database import get_connection, persist_move
from src.config import MAX_ITERATIONS


@dataclass
class Solution:
    """Complete solution with reasoning trace."""
    initial_state: PuzzleState
    final_state: PuzzleState
    moves: List[Move]
    reasoning_trace: List[str]
    success: bool
    iterations: int


def is_goal_state(state: PuzzleState) -> bool:
    """Check if puzzle is solved."""
    # Simple goal: all pieces in top-left corner or specific pattern
    # This is a placeholder - actual goal depends on puzzle type
    if not state.board:
        return False
    
    # Count non-empty cells
    non_empty = sum(1 for row in state.board for cell in row if cell)
    
    # Goal: minimize moves or reach specific configuration
    # For demo, consider solved if only one piece remains or specific pattern
    return non_empty <= 1


def solve_puzzle(initial_state: PuzzleState) -> Solution:
    """Solve puzzle using external reasoner and return solution."""
    if not validate_state(initial_state):
        return Solution(
            initial_state=initial_state,
            final_state=initial_state,
            moves=[],
            reasoning_trace=["Invalid initial state"],
            success=False,
            iterations=0
        )
    
    current_state = initial_state
    moves = []
    reasoning_trace = []
    
    # Create solution record in database
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO solutions (initial_state, final_state, move_count, success, reasoning_trace)
            VALUES (?, ?, ?, ?, ?)
        """, (str(initial_state), str(initial_state), 0, 0, ""))
        solution_id = cursor.lastrowid
    
    for iteration in range(MAX_ITERATIONS):
        if is_goal_state(current_state):
            reasoning_trace.append(f"Goal state reached at iteration {iteration}")
            
            # Update solution record
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    UPDATE solutions
                    SET final_state = ?, move_count = ?, success = 1, reasoning_trace = ?
                    WHERE id = ?
                """, (str(current_state), len(moves), json.dumps(reasoning_trace), solution_id))
            
            return Solution(
                initial_state=initial_state,
                final_state=current_state,
                moves=moves,
                reasoning_trace=reasoning_trace,
                success=True,
                iterations=iteration
            )
        
        valid_moves = generate_valid_moves(current_state)
        if not valid_moves:
            reasoning_trace.append(f"No valid moves at iteration {iteration}")
            break
        
        # Query external reasoner
        reasoner_result = query_reasoner(current_state, valid_moves)
        reasoning_trace.append(f"Iteration {iteration}: {reasoner_result.get('reasoning', 'No reasoning')}")
        
        selected_move = reasoner_result.get('selected_move')
        if not selected_move:
            reasoning_trace.append("No move selected by reasoner")
            break
        
        # Apply move
        moves.append(selected_move)
        current_state = current_state.apply_move(selected_move)
        
        # Persist move
        persist_move(solution_id, len(moves), {
            'from_pos': selected_move.from_pos,
            'to_pos': selected_move.to_pos,
            'piece': selected_move.piece,
            'state_after': str(current_state),
            'reasoning': reasoner_result.get('reasoning', '')
        })
    
    # Update final solution record
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE solutions
            SET final_state = ?, move_count = ?, success = 0, reasoning_trace = ?
            WHERE id = ?
        """, (str(current_state), len(moves), json.dumps(reasoning_trace), solution_id))
    
    return Solution(
        initial_state=initial_state,
        final_state=current_state,
        moves=moves,
        reasoning_trace=reasoning_trace,
        success=False,
        iterations=MAX_ITERATIONS
    )
