from entities.boss import Boss

def make_slime_king() -> Boss:
    return Boss(
        "Slime King",
        40,
        30,
        5,
        3,
        1,
        50,
        ["Slime Crown"],
        [
            "Glorp… you will be absorbed.",
            "The crown is mine… and so are you.",
            "Blub… resistance is futile.",
            "I will dissolve you slowly.",
            "The throne of ooze belongs to me!",
            "You step into the domain of slime.",
            "Your strength will feed my mass.",
            "Glooorp… I grow stronger."
        ]
    )

def make_goblin_king() -> Boss:
    return Boss(
        "Goblin King",
        40,
        50,
        7,
        5,
        2,
        70,
        ["Goblin Crown"],
        ["You dare enter MY throne room?",
            "Kneel, weakling. You face the Goblin King!",
            "Gold and glory belong to me!",
            "Guards? No matter. I will crush you myself!",
            "You’ll make a fine trophy in my hall.",
            "Your bones will pave my kingdom!",
            "Is that fear I smell?",
            "Bow before your king!"
        ]
    )

BOSS_FACTORIES = [
    make_slime_king,
    make_goblin_king,
]