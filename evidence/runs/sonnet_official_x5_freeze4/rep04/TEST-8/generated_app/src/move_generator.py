"""Generate all valid moves from a given puzzle state."""
from typing import List
from src.puzzle_state import PuzzleState, Move


def generate_valid_moves(state: PuzzleState) -> List[Move]:
    """Generate all valid moves from current state."""
    moves = []
    rows = len(state.board)
    cols = len(state.board[0]) if rows > 0 else 0
    
    for row in range(rows):
        for col in range(cols):
            piece = state.board[row][col]
            if not piece:
                continue
            
            # Generate moves in all four directions
            directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
            for dr, dc in directions:
                new_row, new_col = row + dr, col + dc
                if 0 <= new_row < rows and 0 <= new_col < cols:
                    target = state.board[new_row][new_col]
                    if not target:  # Empty cell
                        moves.append(Move(
                            from_pos=(row, col),
                            to_pos=(new_row, new_col),
                            piece=piece
                        ))
    
    return moves
