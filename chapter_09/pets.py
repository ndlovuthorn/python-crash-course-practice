pet_0 = {'cat' : 'freddie'}
pet_1 = {'dog' : 'charlie'}
pet_2 = {'hamster' : 'emily'}
pet_3 = {'hawk' : 'pops'}
pets = [pet_0,pet_1,pet_2,pet_3]
for pet_and_owner in pets:
    for pet, owner in pet_and_owner.items():
        print(f"I know that it's {owner.title()}'s {pet}")
