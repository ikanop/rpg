from core.cli_helper import clear
from rich import print


def run_combat(player, enemy):
    clear()
    print(f"a {enemy.name} appeared!")
    while True:
        print()
        print(f"You: {player.health}/{player.max_health} HP")
        print(f"{enemy.name}: {enemy.health} HP")
        print()
        while True:
            try:
                choice = int(input("1. Attack\n"
                                    "2. Use potion\n"
                                    "0. Flee: "))
                if choice in (1, 2, 0):
                    break
                print("Invalid choice.")
            except ValueError:
                print("Please enter a number.")

        if choice == 1:
            enemy.take_damage(player.total_damage)
            player.take_damage(enemy.damage)

            if player.health <= 0:
                player.handle_death()
                clear()
                print("[red]You Died![/red]")
                input("Press Enter to continue...")
                return "player_dead"

            if enemy.health <= 0:
                player.gain_xp(enemy.xp)
                player.coins += enemy.coins
                for item in enemy.loot:
                    player.inventory.add(item)
                clear()
                return "enemy_dead"