class Enemy:
    def __init__(self, name: str, health: int, xp: int, level: int, damage: int, speed: int, coins: int, loot: list | None = None):
        self.name = name
        self.health = health
        self.xp = xp
        self.level = level
        self.damage = damage
        self.speed = speed
        self.coins = coins
        self.loot = loot or []

    def take_damage(self, dmg: int):
        self.health -= dmg
        if self.health < 0:
            self.health = 0