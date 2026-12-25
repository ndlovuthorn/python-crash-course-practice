from pathlib import Path 
import json 

def get_stored_user_info(path):
    """Get stored user_info if available.""" 
    if path.exists():
        contents = path.read_text()  
        user_info = json.loads(contents)  
        return user_info  
    else:
        return None

def get_new_user_info(path):
    """Prompt for new user_info."""  
    user_info = {}
    user_info['username'] = input("What is your name? ")
    user_info['age'] = input("How old are you? ")
    user_info['sex'] = input("Are you a male or female? ")
    contents = json.dumps(user_info)    
    path.write_text(contents)  
    return user_info 

def display_user_info():
    """Displays  user info."""  
    path = Path('user_dictionary.json')
    user_info = get_stored_user_info(path)
    if user_info:
        user = input(f"By any chance are you {user_info['username']}? ").lower()
        if user == 'yes' or user == 'y':
            print(f"I remember you,your username is {user_info['username']}\nAnd you are a/an {user_info['age']} year old human {user_info['sex']}")
        else:
            get_new_user_info(path)
            print("Thank you,I will remember that")
                        
    else:
        get_new_user_info(path)
        print("Thank you,I will remember that")

display_user_info()
