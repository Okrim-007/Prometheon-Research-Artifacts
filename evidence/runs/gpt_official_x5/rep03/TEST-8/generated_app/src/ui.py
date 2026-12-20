from puzzle_state import PuzzleState
from move import Move
from typing import List, Optional


def display_state(state: PuzzleState) -> None:
    print('Current Puzzle State:')
    print(f"  Left bank: {', '.join(sorted(state.left_bank)) if state.left_bank else '(none)'}")
    print(f"  Right bank: {', '.join(sorted(state.right_bank)) if state.right_bank else '(none)'}")
    print(f"  Boat is on the {state.boat_position} bank.")
    print()


def prompt_move_selection(moves: List[Move]) -> Optional[Move]:
    if not moves:
        print('No moves available.')
        return None

    print('Available moves:')
    for i, move in enumerate(moves, 1):
        if move.item is None:
            desc = f"Boat moves alone from {move.from_bank} to {move.to_bank}"
        else:
            desc = f"Move {move.item} from {move.from_bank} to {move.to_bank}"
        print(f"  {i}. {desc}")

    while True:
        choice = input(f"Select move (1-{len(moves)}): ").strip()
        if choice.isdigit():
            idx = int(choice)
            if 1 <= idx <= len(moves):
                return moves[idx - 1]
        print('Invalid selection, please try again.')


def display_solution(moves: List[Move]) -> None:
    print('\nSolution moves:')
    for i, move in enumerate(moves, 1):
        if move.item is None:
            desc = f"Boat moves alone"
        else:
            desc = f"Move {move.item}"
        print(f"{i}. {desc} from {move.from_bank} to {move.to_bank}")
    print('Puzzle solved!')
