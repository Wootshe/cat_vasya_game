from game.character import Character
from game.spell import Fireball, IceLance, LightningBolt


mage = Character(
    strength=8,
    dexterity=10,
    constitution=12,
    wisdom=15,
    intelligence=18,
    charisma=11,
    character_class="mage",
)

mage.add_spell(Fireball())
mage.add_spell(IceLance())
mage.add_spell(LightningBolt())

print("Модуль 3")
print()

print("Информация о персонаже")
print(f"Класс: {mage.character_class}")
print(f"Здоровье: {mage.current_health}/{mage.max_health}")
print(f"Урон: {mage.damage}")
print(f"Защита: {mage.defense}")
print(f"Мана: {mage.mana}/{mage.max_mana}")
print()

print("Доступные заклинания:")

for index, spell in enumerate(mage.spells):
    print(
        f"{index}. {spell.name} "
        f"| Урон: {spell.damage} "
        f"| Мана: {spell.mana_cost}"
    )

print()

print("Маг использует Fireball")
damage = mage.cast_spell(0)
print(f"Заклинание нанесло {damage} урона")
print(f"Осталось маны: {mage.mana}/{mage.max_mana}")
print()

print("Маг использует Ice Lance")
damage = mage.cast_spell(1)
print(f"Заклинание нанесло {damage} урона")
print(f"Осталось маны: {mage.mana}/{mage.max_mana}")
print()

print("Маг использует Lightning Bolt")
damage = mage.cast_spell(2)
print(f"Заклинание нанесло {damage} урона")
print(f"Осталось маны: {mage.mana}/{mage.max_mana}")