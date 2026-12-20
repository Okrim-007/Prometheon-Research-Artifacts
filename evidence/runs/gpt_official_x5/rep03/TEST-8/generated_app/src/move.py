class Move:
    def __init__(self, item: str, from_bank: str, to_bank: str):
        self.item = item
        self.from_bank = from_bank  # 'left' or 'right'
        self.to_bank = to_bank      # 'left' or 'right'

    def __repr__(self) -> str:
        return f"Move(item='{self.item}', from_bank='{self.from_bank}', to_bank='{self.to_bank}')"
