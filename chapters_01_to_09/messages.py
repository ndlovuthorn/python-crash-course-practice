short_texts = ['hi','sup','whoow','peace']
def show_messages(list_name):
    for name in list_name:
        message = f"{name.title()}"
        print(message)

show_messages(short_texts)
