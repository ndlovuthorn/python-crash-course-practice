from user import User

class Privileges:
    """lists the priviliges an admin has"""
    
    def __init__(self,privileges = ["can ban users","can delete posts","can add posts"]):
        """Initializes attributes"""
        self.privileges = privileges
        
    def show_privileges(self):
        """Shows admin priviliges"""
        print("\nAdmin privileges include : ")
        for privilege in self.privileges:
            print(privilege.upper())

class Admin(User):
    """Tries to describe an admin"""
    
    def __init__(self, first_name, last_name, username, age, location):
        """Initializes attributes"""
        super().__init__(first_name, last_name, username, age, location)
        self.privileges = Privileges()
             