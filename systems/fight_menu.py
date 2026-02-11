from core.cli_helper import clear
from core.menu import Menu
from .combat import run_combat
from .dungeon import run_dungeon
from .encounters import random_enemy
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
        run_dungeon()

    while running:
        Menu(
            "Fight Menu",
            [
                ("Normal Fight", do_normal),
                ("Dungeon", do_dungeon),
                ("Back", do_back)
            ],
        ).run()
