from data.enemies import ENEMY_FACTORIES
from entities.enemy import Enemy
import random

def random_enemy() -> Enemy:
    return random.choice(ENEMY_FACTORIES)()