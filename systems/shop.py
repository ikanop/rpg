from core.cli_helper import clear
from rich.text import Text
from rich import print
from enum import Enum

class ShopType(Enum):
    Potion = 1
    Weapon = 2
    Armor = 3

class Shop:
    def __init__(self, items, name: str, shop_type: ShopType):
        self.items = items
        self.name = name
        self.shop_type = shop_type

    def run_shop(self, player):
        clear()
        print(f"Welcome to {self.name} ({self.shop_type.name})")
        while True:

            print("0. back")
            for idx, item in enumerate(self.items, start=1):
                print(f"{idx}. {item.name}: [bright_yellow]{item.price}[/bright_yellow]")
                if item.description:
                    print(f"   {item.description}")

            try:
                selected_index = int(input("Choose an option: "))

                if selected_index == 0:
                    clear()
                    return

                if selected_index < 0 or selected_index > len(self.items):
                    raise ValueError

            except ValueError:
                print(Text("not a valid input", style="red"))
                continue

            selected_item = self.items[selected_index - 1]

            if player.gold >= selected_item.price:
                player.gold -= selected_item.price
                player.inventory.add(selected_item)
                print()
                print(
                    f"you bought a {selected_item.name}, "
                    f"you now have "
                    f"[bright_yellow]{player.gold}[/bright_yellow] gold left"
                )
                print()

            else:
                print()
                print(
                    f"[red]you don't have enough gold, "
                    f"you only have "
                    f"[bright_yellow]{player.gold}[/bright_yellow] gold[/red]"
                )
                print()