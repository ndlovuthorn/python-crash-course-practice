favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
    }
recommended_people = ['jake','sarah','edward','fin']
for person in recommended_people:
    if person in favorite_languages:
        print(f'{person.title()},thank you for responding')
    else:
        print(f'{person.title()},wanna take part in the poll')
