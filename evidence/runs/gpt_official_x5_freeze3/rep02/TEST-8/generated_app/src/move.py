from dataclasses import dataclass

@dataclass(frozen=True)
class Move:
    item: str  # item moved with farmer, or 'farmer' alone
    source_bank: str  # 'left' or 'right'
    destination_bank: str  # 'left' or 'right'

    def __str__(self) -> str:
        if self.item == 'farmer':
            return f'Move farmer alone from {self.source_bank} to {self.destination_bank}'
        else:
            return f'Move farmer and {self.item} from {self.source_bank} to {self.destination_bank}'
