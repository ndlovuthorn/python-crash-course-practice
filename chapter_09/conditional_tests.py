charmander = 10
charizard = 50
print("Charizard is much stronger than chamander")
print(charmander < charizard)
print("\nCharizard is weaker than charmander")
print(charmander > charizard)
print()
pokemon = 'Pichu'
print(pokemon == 'pichu')
print(pokemon.lower() == 'pichu')
level = 100
print(level > 100)
print(level < 50)
print(level >=100)
print(level <= 100)
print()
level_0 = 120
print(level > 110 and level_0 > 110)
level = 115
print(level > 110 and level_0 > 110)
print()
print(level > 116 or level_0 > 110)
print(level > 120 or level_0 > 120)
print()
names = ["dark","front","valor","ivory","percy"]
print('dark' in names)
name = 'peace'
if name not in names:
    print(f"Not in names")
