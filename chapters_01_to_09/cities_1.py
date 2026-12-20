def describe_city(city, country = 'America'):
    """Prints a simple sentence of a city and it's country"""
    print(f"{city.title()} is in {country.title()}")
describe_city('south africa','africa')
describe_city(city = 'new york')
describe_city(city = 'manhattan')
