from typing import Optional
from puzzle_state import PuzzleState
from move import Move
from reasoning import ReasoningClient, ReasoningRequest
from persistence import save_puzzle_state, load_puzzle_state


def run_cli() -> None:
    print("Welcome to the Puzzle Solver CLI")

    # Try to load saved state
    state = load_puzzle_state("puzzle_state.json")
    if state is None:
        # Initialize default puzzle state
        # Example: items A, B, C on left bank, right bank empty, boat on left
        state = PuzzleState(left_bank={"A", "B", "C"}, right_bank=set(), boat_on_left=True)

    reasoning_client = ReasoningClient()

    while True:
        print()
        print("Current state:")
        print(f"  Left bank: {sorted(state.left_bank)}")
        print(f"  Right bank: {sorted(state.right_bank)}")
        print(f"  Boat is on the {'left' if state.boat_on_left else 'right'} bank")

        # Get valid moves
        request = ReasoningRequest(current_state=state)
        response = reasoning_client.get_valid_moves(request)

        if not response.valid_moves:
            print("No valid moves available. Puzzle may be solved or stuck.")
            break

        print("Valid moves:")
        for i, move in enumerate(response.valid_moves, 1):
            print(f"  {i}. Move item '{move.item}'")
        print("  0. Quit")

        choice = input("Select a move by number: ").strip()
        if choice == "0":
            print("Exiting.")
            break

        try:
            choice_num = int(choice)
            if not (1 <= choice_num <= len(response.valid_moves)):
                print("Invalid choice number.")
                continue
        except ValueError:
            print("Invalid input, please enter a number.")
            continue

        selected_move = response.valid_moves[choice_num - 1]

        try:
            new_state = state.move_item(selected_move.item)
        except ValueError as e:
            print(f"Error applying move: {e}")
            continue

        if not new_state.is_valid():
            print("Move results in invalid state. Try a different move.")
            continue

        state = new_state
        save_puzzle_state(state, "puzzle_state.json")

        # Check for solved condition: all items on right bank
        if len(state.right_bank) == 3 and not state.boat_on_left:
            print("Congratulations! Puzzle solved.")
            break
