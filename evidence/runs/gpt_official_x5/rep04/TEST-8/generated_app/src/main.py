from src.puzzle_state_manager import PuzzleStateManager
from src.ui import run_ui_loop


def main() -> None:
    # Initialize PuzzleStateManager with optional log file
    state_manager = PuzzleStateManager(log_file="puzzle_state.log")

    # Run the UI loop
    run_ui_loop(state_manager)


if __name__ == "__main__":
    main()
