from src.models import ReasoningRequest, ReasoningResponse, PuzzleState

# This is a stub for the external reasoning system.
# For demonstration, it will validate moves as simple bounds checks and simulate a move.

def send_reasoning_request(request: ReasoningRequest) -> ReasoningResponse:
    state = request.state
    move = request.move
    board = state.board
    rows = len(board)
    cols = len(board[0]) if rows > 0 else 0

    # Check bounds
    if not (0 <= move.from_row < rows and 0 <= move.from_col < cols):
        return ReasoningResponse(success=False, message="From position out of bounds.")
    if not (0 <= move.to_row < rows and 0 <= move.to_col < cols):
        return ReasoningResponse(success=False, message="To position out of bounds.")

    piece = board[move.from_row][move.from_col]
    if piece is None:
        return ReasoningResponse(success=False, message="No piece at from position.")

    # For simplicity, allow move only if destination is empty
    if board[move.to_row][move.to_col] is not None:
        return ReasoningResponse(success=False, message="Destination not empty.")

    # Create new board state with move applied
    new_board = [row.copy() for row in board]
    new_board[move.to_row][move.to_col] = piece
    new_board[move.from_row][move.from_col] = None

    new_state = PuzzleState(board=new_board)
    return ReasoningResponse(success=True, message="Move applied.", new_state=new_state)
