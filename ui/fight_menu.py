from core.cli_helper import clear
from ui.menu import Menu
from systems.combat import run_combat
from systems.dungeon import Dungeon
from systems.encounters import random_enemy
from rich import print


def fight_menu(player):
    running =  True

    def do_back():
        nonlocal running
        running = False

    def do_normal():
        enemy = random_enemy()
        result = run_combat(player, enemy)

        if result == "won":
            clear()
            print("[green]You won![/green]")
            input("Press Enter to continue...")

    def do_dungeon():
        dungeon = Dungeon()

    while running:
        Menu(
            "Fight Menu",
            [
                ("Normal Fight", do_normal),
                ("Dungeon", do_dungeon),
            ],
            zero_option=("Back", do_back)
        ).run()
