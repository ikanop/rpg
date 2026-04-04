from core.cli_helper import clear
from rich import print


def run_combat(player, enemy):
    print(f"a {enemy.name} appeared!")
    running = True
    while running:
        print()
        print(f"You: {player.current_hp}/{player.max_hp} HP")
        print(f"{enemy.name}: {enemy.hp} HP")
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
            enemy.receive_damage(player.total_damage)
            player.receive_damage(enemy.damage)

            if player.current_hp <= 0:
                player.on_death()
                clear()
                print("[red]You Died![/red]")
                input("Press Enter to continue...")
                clear()
                return "player_dead"

            if enemy.hp <= 0:
                player.gain_xp(enemy.xp)
                player.gold += enemy.gold
                for item in enemy.loot:
                    player.inventory.add(item)
                clear()
                return "enemy_dead"
            
        if choice == 2:
            potions = [item for item in player.inventory.items if item.type == "potion"]
            print([potion.name for potion in potions])

        if choice == 0:
            return "fled"