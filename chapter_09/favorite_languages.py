favorite_languages = {
    'jen': ['python','rust'],
    'sarah': ['c'],
    'edward': ['rust','go'],
    'phil': ['python','haskell'],
     }
for name, language in favorite_languages.items():
    if len(language) == 1:
        print(f"\n{name.title()}'s favorite language is {language[0].title()}")
    else:
        print(f"\n{name.title()}'s favorite languages are:")
        for languages in language:
            print(f"{languages.title()}")
