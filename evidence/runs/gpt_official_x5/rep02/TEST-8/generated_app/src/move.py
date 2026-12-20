from dataclasses import dataclass

@dataclass(frozen=True)
class Move:
    item: str
    source_bank: str  # 'left' or 'right'
    destination_bank: str  # 'left' or 'right'

    def __repr__(self) -> str:
        return f"Move(item={self.item}, from={self.source_bank}, to={self.destination_bank})"
