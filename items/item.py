class Item:
    def __init__(self, name: str, description: str, price: float, item_type, data=None):
        self.name = name
        self.description = description
        self.price = price
        self.item_type = item_type
        self.data = data