from dataclasses import dataclass

@dataclass(frozen=True)
class Move:
    item: str
    source: str  # 'left' or 'right'
    destination: str  # 'left' or 'right'

    def __post_init__(self):
        if self.source not in ('left', 'right'):
            raise ValueError(f"Invalid source bank: {self.source}")
        if self.destination not in ('left', 'right'):
            raise ValueError(f"Invalid destination bank: {self.destination}")
        if self.source == self.destination:
            raise ValueError("Source and destination banks must differ")

    def __repr__(self) -> str:
        return f"Move(item={self.item}, source={self.source}, destination={self.destination})"
