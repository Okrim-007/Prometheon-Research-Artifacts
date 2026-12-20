from dataclasses import dataclass

@dataclass(frozen=True)
class Move:
    item: str

    def __repr__(self) -> str:
        return f"Move(item={self.item!r})"
