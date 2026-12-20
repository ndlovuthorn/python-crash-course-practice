cities = {
    'johannesburg' : {
        'country' : 'south africa',
        'population' : '100k+',
        'fact' : 'UJ is located here',
        },
    'randburg' : {
        'country' : 'south africa',
        'population' : '50k+',
        'fact' : "Somewhere here ID's can be made",
        },
    'new york' : {
        'country' : 'north america',
        'population' : '250k+',
        'fact' : "It's a concrete jungle where dreams are made",
        },
    }
for city, city_info in cities.items():
    print(f"\nName of city:{city.title()}")
    for attribute, info in city_info.items():
        print(f"{attribute}:{info}") 
