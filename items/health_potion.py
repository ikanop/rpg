from .potion_type import PotionType

class HealthPotion:
    AMOUNTS = {
        PotionType.Minor: 1,
        PotionType.Major: 3,
        PotionType.Super: 5,
    }

    def __init__(self, potion_type: PotionType):
        self.potion_type = potion_type
        self.amount = self.AMOUNTS[potion_type]