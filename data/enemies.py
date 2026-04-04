from entities.enemy import Enemy

def make_slime() -> Enemy:
    return Enemy(
    "Slime",
    6,
    3,
    1,
    1,
    1,
    5,
)

def make_goblin() -> Enemy:
    return Enemy(
    "Goblin",
    10,
    5,
    2,
    2,
    2,
    8,
)


ENEMY_FACTORIES = [
    make_slime,
    make_goblin,
]