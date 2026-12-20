def city_country(city, country):
    """Displays a city and its country in a neat format"""
    city_country = f"{city}, {country}"
    return city_country.title()
print(city_country('johannedburg', 'Randburg'))
print(city_country('New york', 'america'))
print(city_country('reykjavik', 'iceland'))

