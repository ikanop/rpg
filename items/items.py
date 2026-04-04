from .health_potion import HealthPotion
from .item import Item
from .potion_type import PotionType
from .sword import Sword
from .armor import Armor

minor_potion = HealthPotion(PotionType.Minor)
major_potion = HealthPotion(PotionType.Major)
super_potion = HealthPotion(PotionType.Super)

iron_sword = Sword(3)
steel_sword = Sword(6)

iron_armor = Armor(1)
steel_armor = Armor(2)

POTION_SHOP_ITEMS = [
    Item(
        "Minor Health Potion", 
        f"A simple health potion that restores [red]{minor_potion.amount}[/red] HP.", 
        10, 
        "potion", 
        minor_potion
        ),
    Item(
        "Major Health Potion", 
        f"A strong health potion that restores [red]{major_potion.amount}[/red] HP.",  
        20,
        "potion", 
        major_potion
        ),
    Item(
        "Super Health Potion", 
        f"A powerful health potion that restores [red]{super_potion.amount}[/red] HP.",  
        50,
        "potion", 
        super_potion
        ),
]

WEAPON_SHOP_ITEMS = [
    Item(
        "Iron Sword",
        f"A reliable iron sword that deals [red]{iron_sword.damage}[/red] damage.", 
        15, 
        "weapon", 
        iron_sword
        ),
    Item(
        "Steel Sword", 
        f"A finely tempered steel sword that deals [red]{steel_sword.damage}[/red] damage.", 
        30, 
        "weapon", 
        steel_sword
        ),
]

ARMOR_SHOP_ITEMS = [
    Item(
        "Iron Armor", 
        f"Solid iron armor that grants [blue]{iron_armor.defense}[/blue] defense.", 
        20, 
        "armor", 
        iron_armor
        ),
    Item(
        "Steel Armor", 
        f"Reinforced steel armor that grants [blue]{steel_armor.defense}[/blue] defense.", 
        50, 
        "armor", 
        steel_armor
        ),
]