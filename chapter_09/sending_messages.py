def send_messages(draft_listname, final_listname):
    """prints each text message in a list and moves them to another list as its printed"""
    while draft_listname:
        current_message = draft_listname.pop()
        print(f"{current_message.title()}")
        final_listname.append(current_message)
                                  
short_texts = ['hi','sup','whoow','peace']
sent_texts = []
send_messages(short_texts[:], sent_texts)
print()
print(short_texts)
print(sent_texts)
