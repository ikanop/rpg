from dataclasses import dataclass, field

@dataclass
class Enemy:
    name: str
    hp: int
    xp: int
    level: int
    damage: int
    speed: int
    gold: int
    loot: list = field(default_factory=list)

    def __post_init__(self):
        self.max_hp = self.hp

    def receive_damage(self, incoming_damage: int):
        self.hp -= incoming_damage
        if self.hp < 0:
            self.hp = 0