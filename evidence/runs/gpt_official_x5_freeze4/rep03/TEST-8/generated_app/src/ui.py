from typing import Optional
from src.models import PuzzleState, Move
from src.persistence import save_puzzle_state, load_puzzle_state
from src.reasoning_client import send_reasoning_request

SAVE_FILE = 'puzzle_state.json'


def print_board(state: PuzzleState) -> None:
    for row in state.board:
        print(' '.join(str(cell) if cell is not None else '.' for cell in row))


def prompt_move() -> Optional[Move]:
    print("Enter move as: from_row from_col to_row to_col (0-based indices), or 'q' to quit")
    line = input('> ').strip()
    if line.lower() == 'q':
        return None
    parts = line.split()
    if len(parts) != 4:
        print("Invalid input format. Please enter exactly four integers.")
        return prompt_move()
    try:
        from_row, from_col, to_row, to_col = map(int, parts)
        return Move(from_row=from_row, from_col=from_col, to_row=to_row, to_col=to_col)
    except ValueError:
        print("Invalid input. Please enter integers.")
        return prompt_move()


def run_cli() -> None:
    state = load_puzzle_state(SAVE_FILE)
    if state is None:
        # Initialize a default 5x5 board with some pieces
        board = [[None]*5 for _ in range(5)]
        board[0][0] = 1
        board[0][1] = 2
        board[1][0] = 3
        state = PuzzleState(board=board)

    print("Welcome to the Puzzle CLI.")

    while True:
        print("Current board:")
        print_board(state)
        move = prompt_move()
        if move is None:
            print("Exiting.")
            break

        from src.models import ReasoningRequest
        request = ReasoningRequest(state=state, move=move)
        response = send_reasoning_request(request)

        if response.success and response.new_state is not None:
            state = response.new_state
            save_puzzle_state(state, SAVE_FILE)
            print("Move successful.")
        else:
            print(f"Move failed: {response.message}")
