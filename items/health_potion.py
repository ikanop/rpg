from .potion_type import  PotionType

class HealthPotion:
    def __init__(self, potion_type: PotionType):
        self.potion_type = potion_type
        if potion_type == PotionType.Minor:
            self.amount = 30
        elif potion_type == PotionType.Major:
            self.amount = 60
        elif potion_type == PotionType.Super:
            self.amount = 100