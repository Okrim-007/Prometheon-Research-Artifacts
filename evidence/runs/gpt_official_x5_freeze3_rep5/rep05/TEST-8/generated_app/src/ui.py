from typing import Optional
from src.puzzle_state import PuzzleState
from src.move import Move
from src.reasoning_system import ReasoningSystem
from src.persistence import save_move_history


def run_ui_loop(state: PuzzleState, reasoning: ReasoningSystem) -> None:
    print("Welcome to the Farmer-Wolf-Goat-Cabbage Puzzle!")
    print("Your goal is to move all items from the left bank to the right bank.")
    print("Rules:")
    print("- The boat can carry only the farmer and at most one item.")
    print("- The wolf cannot be left alone with the goat.")
    print("- The goat cannot be left alone with the cabbage.")
    print("- The farmer must be on the boat to move.")
    print()

    while True:
        print(state)
        if state.is_finished():
            print("Congratulations! You solved the puzzle.")
            break

        suggestions = reasoning.suggest_next_moves(state)
        if suggestions:
            print("Suggested next moves:")
            for i, move in enumerate(suggestions, 1):
                print(f"  {i}. {move}")
        else:
            print("No valid moves available. Puzzle unsolvable from this state.")
            break

        user_input = input("Enter your move as item name (or 'q' to quit): ").strip().lower()
        if user_input == 'q':
            print("Exiting the puzzle. Goodbye!")
            break

        # Find move matching user input
        selected_move: Optional[Move] = None
        for move in suggestions:
            if move.item.lower() == user_input:
                selected_move = move
                break

        if selected_move is None:
            print(f"Invalid move '{user_input}'. Please try again.")
            continue

        # Validate move again (redundant but safe)
        if not reasoning.is_move_valid(state, selected_move):
            print(f"Move {selected_move} is not valid. Please try again.")
            continue

        # Apply move
        try:
            state.move(selected_move)
            print(f"Moved {selected_move.item} from {selected_move.source_bank} to {selected_move.destination_bank}.")
        except Exception as e:
            print(f"Error applying move: {e}")
            continue

    # After loop, save move history
    save_move_history(state.move_history, 'move_history.log')
    print(f"Move history saved to 'move_history.log'.")