from rich import print
from core.cli_helper import clear

def equip_menu(player):
    clear()
    while True:
        available_equipment = [
            item for item in player.inventory.items
            if item.slot in player.equipment_slots
        ]

        print("[bold]Equip Menu[/bold]\n")
        print("[bold]Currently Equipped:[/bold]")
        for slot_name, equipped_item in player.equipment_slots.items():
            if equipped_item:
                stat_value = next(iter(vars(equipped_item.data).values()), "?")
                print(f"- {slot_name.capitalize()}: {equipped_item.name} (+{stat_value})")
            else:
                print(f"- {slot_name.capitalize()}: None")

        print("\n[bold]Available Items:[/bold]")

        if not available_equipment:
            print("[dim]You have no equippable items.[/dim]")
            input("\nPress Enter to go back...")
            clear()
            return

        for idx, item in enumerate(available_equipment, start=1):
            stat_value = next(iter(vars(item.data).values()))
            print(f"{idx}. {item.name} ({item.slot} +{stat_value})")

        try:
            selected_option = int(input("\nChoose an item to equip (0 to go back)"))

            if selected_option == 0:
                return

            if selected_option < 1 or selected_option > len(available_equipment):
                raise ValueError

        except ValueError:
            print("[red]Invalid choice[/red]")
            continue

        selected_item = available_equipment[selected_option - 1]

        success = player.equip_item(selected_item)

        if success:
            print(f"[green]Equipped {selected_item.name}![/green]")
        else:
            print("[red]Could not equip item.[/red]")