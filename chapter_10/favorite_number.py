from pathlib import Path
import json
def store_number(path):
    """stores favourite number"""
    number = input("What is your favorite number? ")
    contents = json.dumps(number)
    path.write_text(contents)
    print("Thank you,I will remember it")
    
def load_number(path):
    """load favourite number"""
    contents = path.read_text()
    number = json.loads(contents)
    print(f"I know your favorite number! It’s {number}.")

def display_number():
    """
    checks whether the json file exists
    if it does it displays it
    if it does not it stores it
    """
    path = Path('fav_number.json')
    if path.exists():
        load_number(path)
    else:
        store_number(path)
display_number()
