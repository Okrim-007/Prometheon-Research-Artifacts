from src.entities import PuzzleState, Move
from src.puzzle_state_manager import PuzzleStateManager
from src.reasoning_client import send_reasoning_request
from typing import Optional


def run_ui_loop(state_manager: PuzzleStateManager) -> None:
    print("Welcome to the Puzzle Solver CLI.")

    # Input initial state
    initial_state_str = input("Enter initial puzzle state (string): ").strip()
    while not initial_state_str:
        print("Initial state cannot be empty.")
        initial_state_str = input("Enter initial puzzle state (string): ").strip()

    initial_state = PuzzleState(state_str=initial_state_str)
    state_manager.set_initial_state(initial_state)

    while True:
        current_state = state_manager.get_current_state()
        if current_state is None:
            print("No current state available. Exiting.")
            break

        print(f"\nCurrent puzzle state: {current_state.state_str}")

        # Request valid moves from reasoning client
        reasoning_request = ReasoningRequest(current_state=current_state)
        reasoning_response = send_reasoning_request(reasoning_request)

        valid_moves = reasoning_response.valid_moves
        if not valid_moves:
            print("No valid moves available. Puzzle may be solved or stuck.")
            break

        print("Valid moves:")
        for idx, move in enumerate(valid_moves, start=1):
            print(f"  {idx}. {move.description}")

        user_input = input("Select move number to apply or 'q' to quit: ").strip()
        if user_input.lower() == 'q':
            print("Exiting puzzle solver.")
            break

        try:
            move_index = int(user_input) - 1
            if move_index < 0 or move_index >= len(valid_moves):
                print("Invalid move number. Please try again.")
                continue
        except ValueError:
            print("Invalid input. Please enter a move number or 'q' to quit.")
            continue

        selected_move = valid_moves[move_index]
        state_manager.apply_move(selected_move)
        print(f"Move applied: {selected_move.description}")
