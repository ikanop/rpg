from .health_potion import HealthPotion
from .item import Item
from .potion_type import PotionType
from .sword import Sword

POTION_SHOP_ITEMS = [
    Item("Potion", "Health potion", 10, "potion", HealthPotion(PotionType.Minor)),
    Item("Major Health Potion", "Health potion",  20, "potion", HealthPotion(PotionType.Major))
]

WEAPON_SHOP_ITEMS = [
    Item("Iron Sword", "A sturdy iron blade", 15, "weapon", Sword(3)),
    Item("Steel Sword", "A sturdy steel blade", 30, "weapon", Sword(6))
]