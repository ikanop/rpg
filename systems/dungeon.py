from core.cli_helper import clear
from systems.combat import run_combat
from systems.encounters import random_enemy
from data.bosses import BOSS_FACTORIES
import random


class Dungeon:
    def __init__(self, player):
        num_rooms = 3
        for i in range(num_rooms):
            clear()
            print(f"Room {i + 1}:")
            enemy = random_enemy()
            print(f"You encounter {enemy.name}!")

            result = run_combat(player, enemy)

            if result == "player_dead":
                print("You were defeated!")
                return

            if result == "fled":
                print("You fled the dungeon!")
                return

            input("Press Enter to continue...")

        clear()
        boss_factory = random.choice(BOSS_FACTORIES)
        boss = boss_factory()
        print(f"Boss Room! You face {boss.name}!")

        result = run_combat(player, boss)

        if result == "player_dead":
            print("You were defeated by the boss!")
        else:
            print("You cleared the dungeon!")
