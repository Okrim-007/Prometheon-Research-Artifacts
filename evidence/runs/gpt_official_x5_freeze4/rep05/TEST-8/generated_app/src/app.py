from src.entities import PuzzleState, ReasoningRequest
from src.persistence import PuzzleStateManager, MoveLogger
from src.reasoning_client import ReasoningClient
from src.ui import PuzzleCLI


def main() -> None:
    # Initialize puzzle with a simple example state
    initial_state = PuzzleState(tiles=(1, 2, 3, 0))  # 0 represents empty
    state_manager = PuzzleStateManager(initial_state)
    move_logger = MoveLogger(filepath='moves.log')
    reasoning_client = ReasoningClient()
    ui = PuzzleCLI()

    while True:
        current_state = state_manager.get_state()
        ui.display_state(current_state)

        request = ReasoningRequest(state=current_state)
        response = reasoning_client.request_reasoning(request)

        ui.display_moves(response.valid_moves)

        move = ui.prompt_move(response.valid_moves)
        if move is None:
            print('Exiting puzzle solver.')
            break

        # For demonstration, update state by rotating tiles (dummy logic)
        # In real app, apply move to state properly
        tiles = list(current_state.tiles)
        # Rotate tiles left by one as dummy update
        tiles = tiles[1:] + tiles[:1]
        new_state = PuzzleState(tiles=tuple(tiles))

        state_manager.update_state(new_state)
        move_logger.log_move(move)

        print(f'Move applied: {move.description}\n')


if __name__ == "__main__":
    main()
