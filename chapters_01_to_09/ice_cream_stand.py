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
                    
class IceCreamStand(Restaurant):
    """A simple attempt to model an Ice cream stand which is a type of restaurant"""
    
    def  __init__(self, restaurant_name, cuisine_type):
        """Initializes attributes of the child and parent class"""
        self.flavors = ['vanilla']
        super().__init__(restaurant_name, cuisine_type)
        
    def display_flavours(self):
        """Displays the listed flavours"""
        print("listed flavor(s) : ")
        for flavor in self.flavors:
            print(flavor.title())

my_icecream = IceCreamStand("ice king's", 'ice cream')
my_icecream.describe_restaurant()
my_icecream.display_flavours()

