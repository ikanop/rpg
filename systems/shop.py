from core.cli_helper import clear
from rich.text import Text
from rich import print
from enum import Enum

class ShopType(Enum):
    Potion = 1
    Weapon = 2
    Armour = 3

class Shop:
    def __init__(self, items, name: str, shop_type: ShopType = ShopType.Potion):
        self.items = items
        self.name = name
        self.shop_type = shop_type

    def run_shop(self, player):
        clear()
        print(f"Welcome to {self.name}")
        while True:

            shop_menu = "0. exit\n"
            for idx, item in enumerate(self.items):
                shop_menu += f"{idx + 1}. {item.name}: [bright_yellow]{item.price}[/bright_yellow]\n"
            shop_menu = shop_menu.rstrip()

            try:
                print(shop_menu)
                shop_choice = int(input("Choose an option: "))

                if shop_choice == 0:
                    clear()
                    return

                if shop_choice < 0 or shop_choice > len(self.items):
                    raise ValueError

            except ValueError:
                print(Text("not a valid input", style="red"))
                continue

            choice = self.items[shop_choice - 1]

            if player.coins >= choice.price:
                player.coins -= choice.price
                player.inventory.add(choice)
                print()
                print(
                    f"you bought a {choice.name}, "
                    f"you now have "
                    f"[bright_yellow]{player.coins}[/bright_yellow] coins left"
                )
                print()

            else:
                print()
                print(
                    f"[red]you don't have enough coins, "
                    f"you only have "
                    f"[bright_yellow]{player.coins}[/bright_yellow] coins[/red]"
                )
                print()