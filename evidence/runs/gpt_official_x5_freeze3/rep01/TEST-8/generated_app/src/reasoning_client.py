from src.entities import PuzzleState, Move
from typing import Optional

# Simulated external reasoning system interface

def request_next_move(state: PuzzleState) -> Optional[Move]:
    """
    Request the next move from the external reasoning system given the current puzzle state.
    For demonstration, this function implements a trivial heuristic to find a valid move.
    """
    # Find the empty space (0) position
    board = state.board
    rows = len(board)
    cols = len(board[0]) if rows > 0 else 0

    empty_pos = None
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == 0:
                empty_pos = (r, c)
                break
        if empty_pos is not None:
            break

    if empty_pos is None:
        return None  # Invalid state, no empty space

    r, c = empty_pos

    # Try to move a tile into the empty space from adjacent positions
    directions = [
        ('up', (r + 1, c)),
        ('down', (r - 1, c)),
        ('left', (r, c + 1)),
        ('right', (r, c - 1))
    ]

    for direction, (nr, nc) in directions:
        if 0 <= nr < rows and 0 <= nc < cols:
            tile = board[nr][nc]
            if tile != 0:
                return Move(tile=tile, direction=direction)

    return None
