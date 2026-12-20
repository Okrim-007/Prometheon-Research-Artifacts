from src.entities import PuzzleState, Move, ReasoningRequest
from src.reasoning_client import send_reasoning_request
from src.persistence import PuzzleSessionManager
from src.ui import display_puzzle_state, display_valid_moves, get_user_move_selection, display_success_message
from typing import List, Optional


def generate_valid_moves(state: PuzzleState) -> List[Move]:
    # Dummy implementation: find any piece and allow moving it one step right if empty
    moves = []
    board = state.board
    rows = len(board)
    cols = len(board[0]) if rows > 0 else 0
    for r in range(rows):
        for c in range(cols):
            if board[r][c] is not None:
                to_c = c + 1
                if to_c < cols and board[r][to_c] is None:
                    moves.append(Move(from_pos=(r, c), to_pos=(r, to_c), description=f"Move piece at ({r},{c}) to ({r},{to_c})"))
    return moves


def apply_move_to_state(state: PuzzleState, move: Move) -> PuzzleState:
    # Create a new board with the move applied
    new_board = [row[:] for row in state.board]
    r1, c1 = move.from_pos
    r2, c2 = move.to_pos
    piece = new_board[r1][c1]
    new_board[r1][c1] = None
    new_board[r2][c2] = piece
    return PuzzleState(board=new_board)


def is_solved(state: PuzzleState) -> bool:
    # Dummy solved condition: piece is in the last column
    for row in state.board:
        if row and row[-1] is not None:
            return True
    return False


def main() -> None:
    # Initial puzzle state: 3x3 board with one piece at (0,0)
    initial_board = [
        ["P", None, None],
        [None, None, None],
        [None, None, None]
    ]
    state = PuzzleState(board=initial_board)
    session = PuzzleSessionManager(initial_state=state, log_file="puzzle_session.log")

    while True:
        display_puzzle_state(session.current_state)
        if is_solved(session.current_state):
            display_success_message()
            break

        valid_moves = generate_valid_moves(session.current_state)
        if not valid_moves:
            print("No valid moves available. Puzzle unsolved.")
            break

        display_valid_moves(valid_moves)

        # Ask reasoning system for a move
        request = ReasoningRequest(current_state=session.current_state, valid_moves=valid_moves)
        response = send_reasoning_request(request)

        chosen_move: Optional[Move] = response.chosen_move

        if chosen_move is None:
            # If reasoning system did not choose, ask user
            print("Reasoning system did not choose a move.")
            chosen_move = get_user_move_selection(valid_moves)
        else:
            print(f"Reasoning system chose move: {chosen_move.description or chosen_move}")

        new_state = apply_move_to_state(session.current_state, chosen_move)
        session.apply_move(chosen_move, new_state)


if __name__ == "__main__":
    main()
