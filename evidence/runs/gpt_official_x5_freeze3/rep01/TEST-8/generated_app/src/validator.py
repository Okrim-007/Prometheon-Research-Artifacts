from src.entities import PuzzleState, Move
from typing import Literal

VALID_DIRECTIONS = {'up', 'down', 'left', 'right'}


def validate_move(state: PuzzleState, move: Move) -> bool:
    """
    Validate that the move is legal given the current puzzle state.
    """
    if move.direction not in VALID_DIRECTIONS:
        return False

    board = state.board
    rows = len(board)
    cols = len(board[0]) if rows > 0 else 0

    # Find the empty space
    empty_pos = None
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == 0:
                empty_pos = (r, c)
                break
        if empty_pos is not None:
            break

    if empty_pos is None:
        return False

    er, ec = empty_pos

    # Find the tile position
    tile_pos = None
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == move.tile:
                tile_pos = (r, c)
                break
        if tile_pos is not None:
            break

    if tile_pos is None:
        return False

    tr, tc = tile_pos

    # Check if the tile is adjacent to the empty space
    if abs(tr - er) + abs(tc - ec) != 1:
        return False

    # Check if the move direction matches the tile movement into the empty space
    # The tile moves into the empty space, so the empty space moves opposite direction
    # For example, if tile is above empty space, direction must be 'down'

    if move.direction == 'up' and (tr == er + 1 and tc == ec):
        return True
    if move.direction == 'down' and (tr == er - 1 and tc == ec):
        return True
    if move.direction == 'left' and (tr == er and tc == ec + 1):
        return True
    if move.direction == 'right' and (tr == er and tc == ec - 1):
        return True

    return False
