from pathlib import Path

path = Path('guest_book.txt')
guest_list = ''
while True:
    attempt = input("Would you like to continue(press y)""\n(press any other letter to quit): ")
    if attempt.lower() == 'y':
        name = input('Enter the name of the guest: ')
        guest_list += f'\n>{name.title()}'
    else:
        break
path.write_text(guest_list)
