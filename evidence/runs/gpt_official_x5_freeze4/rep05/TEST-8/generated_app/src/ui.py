from typing import List, Optional
from src.entities import PuzzleState, Move

class PuzzleCLI:
    def __init__(self):
        pass

    def display_state(self, state: PuzzleState) -> None:
        # Simple display: print tiles in a line
        print('Current Puzzle State:')
        print(' '.join(str(t) for t in state.tiles))

    def display_moves(self, moves: List[Move]) -> None:
        print('Available Moves:')
        for i, move in enumerate(moves, 1):
            print(f'{i}. {move.description}')

    def prompt_move(self, moves: List[Move]) -> Optional[Move]:
        if not moves:
            print('No moves available.')
            return None
        while True:
            choice = input(f'Select move (1-{len(moves)}) or q to quit: ').strip()
            if choice.lower() == 'q':
                return None
            if choice.isdigit():
                idx = int(choice)
                if 1 <= idx <= len(moves):
                    return moves[idx - 1]
            print('Invalid input, please try again.')
