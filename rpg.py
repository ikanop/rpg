from rich.text import Text
from rich.prompt import Prompt
from rich import print
from core.cli_helper import clear
import random



class Enemy:
    def __init__(self, name, health, damage, speed, coins, experience):
        self.name = name
        self.health = health
        self.damage = damage
        self.speed = speed
        self.coins = coins
        self.experience = experience

    def take_damage(self, player):
        clear()
        self.health -= player.base_damage + player.weapon_damage
        if self.health <= 0:
            return True
        return False



    enemies = {
        "goblin": ("Goblin", 10, 2, 1, 5, 3),
        "slime": ("Slime", 8, 1, 1, 2, 1)
    }

items = {
    1: ("potion", 10, 5),
    2: ("sword", 20, 1)
}


def main_menu(self):
    clear()
    game_running = True
    while game_running:
        try:
            menu_choice = int(
                Prompt.ask(
                    "1. fight\n"
                    "2. stats\n"
                    "3. shop\n"
                    "4. Exit game\n"
                    "Input choice"
                )
            )

            if menu_choice not in (1, 2, 3, 4):
                raise ValueError

        except ValueError:
            clear()
            print(Text("not a valid input", style="red"))
            continue

        if menu_choice == 1:
            fight(player)

        elif menu_choice == 2:
            clear()
            player.stats()

        elif menu_choice == 3:
            shop_choices = ""
            for idx, shop in enumerate(game.shops):
                shop_choices += f"{idx + 1}. {shop.name}\n"
            shops_choice = int(
                    Prompt.ask(
                        shop_choices
                    )
                )
            game.shops[shops_choice - 1].open(player)

        elif menu_choice == 4:
            game_running = False


def fight(player):
    clear()
    name, health, damage, speed, coins, experience = random.choice(list(Enemy.enemies.values()))
    enemy = Enemy(name, health, damage, speed, coins, experience)

    while enemy.health > 0 and player.health > 0:
        print(f"{enemy.name}: Health: [red]{enemy.health}[/red]")

        try:
            fight_choice = int(
                Prompt.ask(
                    "do you want to\n"
                    "1. Attack 2. Use potion 3. Flee"
                )
            )

            if fight_choice == 1:
                enemy_dead = enemy.take_damage(player)
                if enemy_dead:
                    enemy.handle_death()
                    return

                dead = player.take_damage(enemy)
                if dead:
                    player.handle_death()
                    return
                print()

            if fight_choice == 2:
                if "potion" not in player.inventory:
                    print("You dont have any potions")
                else:
                    for _, (name, _, heal) in items.items():
                        if name == "potion":
                            player.health += heal
                            break


            if fight_choice == 3:
                if player.health <= 1:
                    print("[red]You lack the strength to flee[/red]")
                    continue
                while True:
                    clear()
                    try:
                        confirm = int(
                            Prompt.ask(
                                "Fleeing will make you [bold]lose [red]10%[/red][/bold] of your health, are you sure you want to flee?\n"
                                "1. Keep fighting 2. Flee"
                            )
                        )

                        if confirm not in (1, 2):
                            raise ValueError

                    except ValueError:
                        print(Text("not a valid input", style="red"))
                        continue

                    if confirm == 1:
                        clear()
                        break

                    if confirm == 2:
                        player.health = int(player.health * 0.9)
                        clear()
                        return


            if fight_choice not in [1, 2, 3]:
                raise ValueError

        except ValueError:
            print(Text("not a valid input", style="red"))
            continue
