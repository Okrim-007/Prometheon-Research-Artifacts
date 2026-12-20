from typing import List
from src.models import PuzzleState, ReasoningRequest, ReasoningResponse, Move

# This function simulates an external reasoning system.
# For demonstration, it returns all possible moves by moving any non-zero tile up if possible.

def send_reasoning_request(request: ReasoningRequest) -> ReasoningResponse:
    state = request.state
    board = state.board
    rows = len(board)
    cols = len(board[0]) if rows > 0 else 0
    valid_moves: List[Move] = []

    for r in range(rows):
        for c in range(cols):
            if board[r][c] != 0:
                # Try to move up if possible
                if r > 0 and board[r-1][c] == 0:
                    valid_moves.append(Move(from_pos=(r, c), to_pos=(r-1, c)))

    # Check if solved: all tiles in ascending order left to right, top to bottom ignoring zeros
    flattened = [tile for row in board for tile in row if tile != 0]
    is_solved = flattened == sorted(flattened)

    return ReasoningResponse(valid_moves=valid_moves, is_solved=is_solved)
