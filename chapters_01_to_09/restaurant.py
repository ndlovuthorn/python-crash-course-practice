class Restaurant:
    """A simple model for restaurants"""
    
    def __init__(self, restaurant_name, cuisine_type):
        """Initialize name and cuisine_type"""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
    
    def describe_restaurant(self):
        """Displays the name and cuisine type of a restaurant"""
        print(f"The restaurant's name is {self.restaurant_name.title()} and "
            f"they serve {self.cuisine_type}")

    def open_restaurant(self):
        """Indicates that a restaurant is open"""
        print(f"{self.restaurant_name.title()} is now open!")