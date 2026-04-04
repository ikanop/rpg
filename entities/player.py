from systems.inventory import Inventory
from rich.table import Table
from rich.console import Console
from rich.padding import Padding
from rich.text import Text

class Player:
    def __init__(self):
        self.max_hp = 10
        self.current_hp = self.max_hp
        self.xp = 0
        self.level = 1
        self.base_damage = 1
        self.attack_speed = 1
        self.gold = 100
        self.inventory = Inventory()
        self.equipment_slots = {
            "weapon": None,
            "armor": None,
        }


    def receive_damage(self, incoming_damage):
        incoming_damage = max(1, incoming_damage - self.defense)
        self.current_hp -= incoming_damage
        if self.current_hp < 0:
            self.current_hp = 0


    def display_stats(self):
        table = Table(title="Player Stats")

        table.add_column(Padding("Stats", (0, 3, 0, 0)), justify="left")
        table.add_column(Padding("Value", (0, 0, 0, 3)), justify="right")

        table.add_row(
            "HP",
            Text(f"{self.current_hp}/{self.max_hp}", style="green")
        )
        table.add_row(
            "Defense",
            Text(f"{self.defense}", style="blue")
        )
        table.add_row(
            "Experience",
            Text(f"{self.xp}/10", style="cyan")
        )
        table.add_row(
            "Level",
            Text(f"{self.level}", style="magenta")
        )
        table.add_row(
            "Damage",
            Text(f"{self.total_damage}", style="red")
        )
        table.add_row(
            "Attack Speed",
            Text(f"{self.attack_speed}", style="bright_green")
        )
        table.add_row(
            "Gold",
            Text(f"{self.gold}", style="bright_yellow")
        )
        table.add_row(
            "Inventory",
            Text(self.inventory.get_items())
        )

        console = Console()
        console.print("", table)


    def on_death(self):
        self.gold = round(self.gold * 0.85)
        self.current_hp = self.max_hp


    def level_up(self):
        if self.xp >= 10:
            self.level += 1
            self.xp -= 10
            self.base_damage = round(self.level * 1.17)


    def gain_xp(self, amount: int):
        self.xp += round(amount)
        self.level_up()


    @property
    def defense(self) -> int:
        armor_item = self.equipment_slots.get("armor")
        if armor_item is None:
            return 0
        return armor_item.data.defense


    @property
    def weapon_damage(self) -> int:
        weapon_item = self.equipment_slots.get("weapon")
        if weapon_item is None:
            return 0
        return weapon_item.data.damage


    @property
    def total_damage(self) -> int:
        return self.base_damage + self.weapon_damage


    def equip_item(self, item) -> bool:
        slot = item.slot
        if slot not in self.equipment_slots:
            return False

        if item not in self.inventory.items:
            return False

        current = self.equipment_slots[slot]
        if current is not None:
            self.inventory.add(current)

        self.inventory.items.remove(item)
        self.equipment_slots[slot] = item
        return True