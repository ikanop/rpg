class Inventory:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def get_items(self) -> str:
        if not self.items:
            return "empty"
        return ", ". join(item.name for item in self.items)