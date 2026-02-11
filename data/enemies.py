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

def make_slime_king() -> Enemy:
    return Enemy(
        "Slime King",
        40,
        30,
        5,
        3,
        1,
        50,
    )

def make_goblin_king() -> Enemy:
    return Enemy(
        "Goblin King",
        40,
        50,
        7,
        5,
        2,
        70,
    )

ENEMY_FACTORIES = [
    make_slime,
    make_goblin,
]

BOSS_FACTORIES = [
    make_slime_king,
    make_goblin_king,
]