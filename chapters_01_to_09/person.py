person_0 = {'first_name' : 'peace','last_name' :'green','age' : 17,'city' : 'randburg'}
person_1 = {'first_name' : 'lauraunt','last_name' :'agreste','age' : 21,'city' : 'paris'}
person_2 = {'first_name' : 'jean','last_name' :'grey','age' : 19,'city' : 'new york'}
people = [person_0,person_1,person_2]
for person in people:
    print(f"\nFirst_name:{person['first_name'].title()}")
    print(f'Last_name:{person['last_name'].title()}')
    print(f"Age:{person['age']}")
    print(f"City:{person['city'].title()}")

