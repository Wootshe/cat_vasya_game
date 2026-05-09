from game.character import Character


warrior = Character(
    strength=14,
    dexterity=8,
    constitution=13,
    wisdom=6,
    intelligence=5,
    charisma=7,
    character_class="warrior",
)

mage = Character(
    strength=8,
    dexterity=10,
    constitution=12,
    wisdom=15,
    intelligence=18,
    charisma=11,
    character_class="mage",
)

hunter = Character(
    strength=10,
    dexterity=16,
    constitution=11,
    wisdom=9,
    intelligence=7,
    charisma=8,
    character_class="hunter",
)

characters = [warrior, mage, hunter]

print("Модуль 2")

for character in characters:
    print()
    print(f"Класс: {character.character_class}")
    print(f"Здоровье: {character.current_health}/{character.max_health}")
    print(f"Урон: {character.damage}")
    print(f"Защита: {character.defense}")