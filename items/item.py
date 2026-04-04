class Item:
    def __init__(self, name: str, description: str, price: float, slot, data=None):
        self.name = name
        self.description = description
        self.price = price
        self.slot = slot
        self.data = data