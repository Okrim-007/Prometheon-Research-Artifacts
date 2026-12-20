from src.models import PuzzleState, ReasoningRequest
from src.reasoning_client import send_reasoning_request
from src.persistence import PuzzleStateManager, MoveHistoryLogger
from src.ui import display_puzzle_state, prompt_user_move, display_success


def main() -> None:
    # Initial puzzle state: 3x3 board with some tiles
    initial_board = [
        [1, 2, 3],
        [4, 0, 6],
        [7, 5, 8]
    ]
    state = PuzzleState(board=initial_board)

    state_manager = PuzzleStateManager(initial_state=state)
    move_logger = MoveHistoryLogger(filepath='move_history.log')

    while True:
        current_state = state_manager.get_state()
        display_puzzle_state(current_state)

        request = ReasoningRequest(state=current_state)
        response = send_reasoning_request(request)

        if response.is_solved:
            display_success()
            break

        move = prompt_user_move(response.valid_moves)
        if move is None:
            print('Exiting the puzzle solver.')
            break

        state_manager.apply_move(move)
        move_logger.log_move(move)

if __name__ == '__main__':
    main()
