from ui.equip_menu import equip_menu
from items.items import POTION_SHOP_ITEMS, WEAPON_SHOP_ITEMS, ARMOR_SHOP_ITEMS
from entities.player import Player
from ui.fight_menu import fight_menu
from systems.shop import Shop, ShopType
from ui.menu import Menu


class Game:
    def __init__(self):
        self.player = Player()
        self.shops = []

    def start(self):
        self.initialize_shops()
        self.main_menu()

    def initialize_shops(self):
        self.shops.append(Shop(POTION_SHOP_ITEMS, "Potion Shop", ShopType.Potion))
        self.shops.append(Shop(WEAPON_SHOP_ITEMS, "Weapon Shop", ShopType.Weapon))
        self.shops.append(Shop(ARMOR_SHOP_ITEMS, "Armor Shop", ShopType.Armor))


    def main_menu(self):
        self.running = True

        def do_fight():
            fight_menu(self.player)

        def do_stats():
            self.player.stats()

        def do_equip():
            equip_menu(self.player)

        def do_shop():
            self.select_shop()

        def do_exit():
            self.running = False

        while self.running:
            Menu(
                "Main Menu",
                [
                    ("Fight", do_fight),
                    ("Stats", do_stats),
                    ("Equip", do_equip),
                    ("Shop", do_shop),
                ],
                zero_option=("Exit game", do_exit)
            ).run()

    def select_shop(self):
        running = True

        def do_back():
            nonlocal running
            running = False

        while running:
            options = []

            for shop in self.shops:
                def enter_shop(shop=shop):
                    shop.run_shop(self.player)

                options.append((shop.name, enter_shop))

            Menu(
                "Choose a shop", 
                options,
                zero_option=("Back", do_back)
            ).run()