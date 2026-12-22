from pathlib import Path

name = input("What is your name? ").title()
path = Path('guest.txt')
path.write_text(name)