from game.character import Character
from game.monster import Monster


hero = Character(
    strength=10,
    dexterity=8,
    constitution=12,
    wisdom=7,
    intelligence=6,
    charisma=5,
)

monster = Monster(
    strength=14,
    dexterity=5,
    constitution=10,
    wisdom=3,
    intelligence=2,
    charisma=1,
)

print("Модуль 1")
print("Персонаж:")
print(f"Максимальное здоровье: {hero.calculate_max_health()}")
print(f"Урон: {hero.calculate_damage()}")
print(f"Защита: {hero.calculate_defense()}")

print()

print("Монстр:")
print(f"Максимальное здоровье: {monster.calculate_max_health()}")
print(f"Урон: {monster.calculate_damage()}")
print(f"Защита: {monster.calculate_defense()}")