from random import randint

class Die:
    """Rolls a number from 1 to 6 randomly"""
    
    def __init__(self,sides = 6):
        """Initializes attribute sides"""
        self.sides = int(sides)
        
    def roll_die(self):
        """Rolls a side"""
        print(randint(1,self.sides))

n_sided_die = Die(20)#n can be any number of your choosing here I chose
for number in range(10):
    n_sided_die.roll_die()
