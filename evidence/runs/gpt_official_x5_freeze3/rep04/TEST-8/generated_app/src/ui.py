from typing import List
from puzzle_state import PuzzleState
from move import Move
from reasoning_client import send_reasoning_request
from reasoning_models import ReasoningRequest
from persistence import StateManager, Logger


def run_ui() -> None:
    print("Welcome to the River Crossing Puzzle Solver")

    # Initialize puzzle state
    # For the classic puzzle, initial left bank has all items, right bank empty, boat on left
    initial_items = {"wolf", "goat", "cabbage"}
    state = PuzzleState(left_bank=initial_items, right_bank=set(), boat_position="left")

    state_manager = StateManager()
    state_manager.set_initial_state(state)

    logger = Logger("puzzle_log.txt")
    logger.log_state(state)

    while True:
        print("\nCurrent state:")
        print(state)

        if state.is_goal():
            print("Congratulations! Puzzle solved.")
            break

        # Request valid moves from reasoning system
        request = ReasoningRequest(current_state=state)
        response = send_reasoning_request(request)

        valid_moves = response.valid_moves

        if not valid_moves:
            print("No valid moves available. Puzzle cannot be solved from this state.")
            break

        print("Valid moves:")
        for i, move in enumerate(valid_moves, 1):
            if move.item == "none":
                print(f"{i}. Move boat alone from {move.source_bank} to {move.destination_bank}")
            else:
                print(f"{i}. Move {move.item} from {move.source_bank} to {move.destination_bank}")

        # User selects move
        while True:
            try:
                choice = int(input(f"Select move (1-{len(valid_moves)}): "))
                if 1 <= choice <= len(valid_moves):
                    break
                else:
                    print("Invalid choice. Try again.")
            except ValueError:
                print("Invalid input. Enter a number.")

        selected_move = valid_moves[choice - 1]

        # Compute new state after move
        new_left = set(state.left_bank)
        new_right = set(state.right_bank)
        new_boat_pos = selected_move.destination_bank

        if selected_move.item != "none":
            if selected_move.source_bank == "left":
                new_left.remove(selected_move.item)
                new_right.add(selected_move.item)
            else:
                new_right.remove(selected_move.item)
                new_left.add(selected_move.item)

        new_state = PuzzleState(left_bank=new_left, right_bank=new_right, boat_position=new_boat_pos)

        # Update state manager and logger
        state_manager.apply_move(selected_move, new_state)
        logger.log_move(selected_move)
        logger.log_state(new_state)

        state = new_state
