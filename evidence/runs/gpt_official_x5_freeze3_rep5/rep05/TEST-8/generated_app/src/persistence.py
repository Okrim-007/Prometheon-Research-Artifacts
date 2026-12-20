from typing import List
from src.move import Move

_move_history: List[Move] = []


def save_move_history(move_history: List[Move], filename: str) -> None:
    with open(filename, 'w', encoding='utf-8') as f:
        for move in move_history:
            f.write(f"{move.item},{move.source_bank},{move.destination_bank}\n")


def load_move_history(filename: str) -> List[Move]:
    moves = []
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(',')
            if len(parts) != 3:
                continue
            item, source_bank, destination_bank = parts
            moves.append(Move(item=item, source_bank=source_bank, destination_bank=destination_bank))
    return moves