from systems.inventory import Inventory
from rich.table import Table
from rich.console import Console
from rich.padding import Padding
from rich.text import Text

class Player:
    def __init__(self):
        self.max_health = 10
        self.health = self.max_health
        self.xp = 0
        self.level = 1
        self.base_damage = 1
        self.speed = 1
        self.coins = 100
        self.inventory = Inventory()
        self.equipment = {
            "weapon": None,
            "armor": None,
        }


    def take_damage(self, dmg):
        dmg = max(1, dmg - self.armor_reduction)
        self.health -= dmg
        if self.health < 0:
            self.health = 0


    def stats(self):
        table = Table(title="Player Stats")

        table.add_column(Padding("Stats", (0, 3, 0, 0)), justify="left")
        table.add_column(Padding("Value", (0, 0, 0, 3)), justify="right")

        table.add_row(
            "Health",
            Text(f"{self.health}/{self.max_health}", style="green")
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
            "Speed",
            Text(f"{self.speed}", style="bright_green")
        )
        table.add_row(
            "Coins",
            Text(f"{self.coins}", style="bright_yellow")
        )
        table.add_row(
            "Inventory",
            Text(self.inventory.get_items())
        )

        console = Console()
        console.print("", table)


    def handle_death(self):
        self.coins = round(self.coins * 0.85)
        self.health = self.max_health


    def level_up(self):
        if self.xp >= 10:
            self.level += 1
            self.xp -= 10
            self.base_damage = round(self.level * 1.17)


    def gain_xp(self, amount):
        self.xp += round(amount)
        self.level_up()


    @property
    def armor_reduction(self) -> int:
        armor_item = self.equipment.get("armor")
        if armor_item is None:
            return 0
        return armor_item.data.defense


    @property
    def weapon_damage(self) -> int:
        weapon_item = self.equipment.get("weapon")
        if weapon_item is None:
            return 0
        return weapon_item.data.damage


    @property
    def total_damage(self) -> int:
        return self.base_damage + self.weapon_damage


    def equip(self, item) -> bool:
        slot = item.item_type
        if slot not in self.equipment:
            return False

        if item not in self.inventory.items:
            return False

        current = self.equipment[slot]
        if current is not None:
            self.inventory.add(current)

        self.inventory.items.remove(item)
        self.equipment[slot] = item
        return True