from typing import List
from puzzle_state import PuzzleState
from move import Move

class UI:
    def display_state(self, state: PuzzleState) -> None:
        print('Current Puzzle State:')
        print(f"  Left bank: {', '.join(sorted(state.left_bank))}")
        print(f"  Right bank: {', '.join(sorted(state.right_bank))}")
        print(f"  Boat is on the {'left' if state.boat_on_left else 'right'} bank")
        print()

    def display_moves(self, moves: List[Move]) -> None:
        print('Available moves:')
        for i, move in enumerate(moves, 1):
            side = 'left' if move.from_left else 'right'
            print(f"  {i}. Move {move.item} from {side} bank")
        print()

    def notify_completion(self) -> None:
        print('Puzzle solved! Congratulations!')

    def prompt_move_choice(self, moves: List[Move]) -> Move:
        while True:
            try:
                choice = input(f"Choose a move (1-{len(moves)}): ")
                idx = int(choice)
                if 1 <= idx <= len(moves):
                    return moves[idx - 1]
            except ValueError:
                pass
            print('Invalid choice, please try again.')
