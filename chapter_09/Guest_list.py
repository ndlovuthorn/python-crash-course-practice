guests = ["valor","darkfuture","percy"]
print(guests)
valor = guests[0]
darkfuture = guests[1]
percy = guests[-1]
print(f"Hey {valor.title()} wanna come have dinner?")
print(f"Sup {percy.title()} up for dinner tonight?")
print(f"Hey {darkfuture.title()} dinner tonight at 5?")
call = guests.pop()
print(f"{call.title()}:Sorry for the let down can't make it")
guests.append("steve")
print(guests)
steve = guests[-1]
print(f"Hey {valor.title()} you still coming over right?")
print(f"Yow {steve.title()}!dinner at my place")
print(f"Hey {darkfuture.title()} don't forget the dinner?")
print("Wow this dinner table is dope and larger,calling backup")
guests.insert(0,"gary")
guests.insert(3,"caspian")
guests.insert(-1,"lloyd")
print(guests)
print(f"{guests[0].title()} gary its an emergency hurry!")
print(f"{guests[3].title()}!hurry..emergency!")
print(f"{guests[-1].title()} dude hurry up your missing out!")
print(f"{guests[-2].title()} my house now!Go!Go!Go!")
print("Shixt it won't arrive in time guess I need only two people")
valor = guests.pop()
caspian = guests.pop(-2)
steve = guests.pop(-3)
dark = guests.pop(1)
print(f"Sorry {valor.title()} its nothing")
print(f"Sorry {caspian.title()} false alarm")
print(f"Im joking {steve.title()},you don't have to come")
print(f"{dark.title()} my brother,unfortunately no dinner at 5")
gary = guests[0]
lloyd = guests[1]
print(f"Hey {gary.title()} don't be late")
print(f"{lloyd.title()} dude where are you!come on!")
print(f"Number guests {len(guests)}")
del guests[1]
del guests[0]
print(guests)
