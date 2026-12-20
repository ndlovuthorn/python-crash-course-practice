class User:
    """Greets and describes users"""

    def __init__(self, first_name, last_name, username, age, location):
        """Initializes attributes first_name,last_name and several others"""
        self.first_name = first_name.title()
        self.last_name = last_name.title()
        self.username = username.title()
        self.age = age
        self.location = location.title()

    def describe_user(self):
        """Creates a brief summary that describes the user"""
        print(f"First_name : {self.first_name}\nLast_name : {self.last_name}\nUsername : {self.username}\nAge : {self.age}\nLocation : {self.location}")

    def greet_user(self):
        """Greets the user"""
        print(f"\nHello {self.username},hope your doing well\n\n")

