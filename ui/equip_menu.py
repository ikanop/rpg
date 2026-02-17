from rich import print
from rich.prompt import Prompt
from core.cli_helper import clear

def equip_menu(player):
    clear()
    while True:
        equippable_items = [
            item for item in player.inventory.items
            if item.item_type in player.equipment
        ]

        if not equippable_items:
            print("[red]You have no equippable items[/red]")
            return

        print("[bold]Equip Menu[/bold]\n")
        print("[bold]Currently Equipped:[/bold]")
        for slot, equipped in player.equipment.items():
            if equipped:
                stat_value = next(iter(vars(equipped.data).values()), "?")
                print(f"- {slot.capitalize()}: {equipped.name} (+{stat_value})")
            else:
                print(f"- {slot.capitalize()}: None")
        print("0. Back")

        for idx, item in enumerate(equippable_items, start=1):
            stat_value = next(iter(vars(item.data).values()))
            print(f"{idx}. {item.name} ({item.item_type} +{stat_value})")


        try:
            choice = int(Prompt.ask("\nChoose an item to equip"))

            if choice == 0:
                return

            if choice < 1 or choice > len(equippable_items):
                raise ValueError

        except ValueError:
            print("[red]Invalid choice[/red]")
            continue

        selected_item = equippable_items[choice - 1]

        success = player.equip(selected_item)

        if success:
            print(f"[green]Equipped {selected_item.name}![/green]")
        else:
            print("[red]Could not equip item.[/red]")