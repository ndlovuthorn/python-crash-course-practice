class Restaurant:
    """A simple model for restaurants"""

    def __init__(self, restaurant_name, cuisine_type):
        """Initialize name and cuisine_type"""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0
                                        
    def describe_restaurant(self):
        """Displays the name and cuisine type of a restaurant"""
        print(f"The restaurant's name is {self.restaurant_name.title()} and "
        f"they serve {self.cuisine_type}")
                                                    
    def open_restaurant(self):
        """Indicates that a restaurant is open"""
        print(f"{self.restaurant_name.title()} is now open!")
    
    def set_number_served(self,servings):
        """Enables setting the number of servings"""
        self.number_served = servings
        
    def increment_number_served(self,surplus):
        """Increments number of servings"""
        self.number_served += surplus
        
    def get_customers_served(self):
        """Displays tge number of servings of a restaurant"""
        print(f"Number of servings : {self.number_served}")
        
restaurant = Restaurant("villy's", "sea food")
restaurant.get_customers_served()

restaurant.set_number_served(12)
restaurant.get_customers_served()
restaurant.increment_number_served(3)
restaurant.get_customers_served()
