rivers ={
    'egypt' : 'nile',
    'america' : 'amazon',
    'madagascar' : 'mozambique',
    }
for place, river in rivers.items():
    print(f'The {river.title()} river runs through {place.title()}')
print()
print('The rivers mentioned above are the:\n')    
for river in rivers.values():
    print(f'{river.title()} river')
print()
print('They are located in the following countries respectively:\n')
for place in rivers.keys():
    print(f'{place.title()}')
