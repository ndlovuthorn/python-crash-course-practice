pizzas = ["peporoni","bacon","pineapple"]
friend_pizzas = pizzas[:]
pizzas.append("extra cheese")
friend_pizzas.append("onions")
print(f"My favourite pizzas are :")
for pizza in pizzas :
    print(pizza)
print(f"\nMy friend's favourite  pizzas are :")
for friend in friend_pizzas:
    print(friend)
