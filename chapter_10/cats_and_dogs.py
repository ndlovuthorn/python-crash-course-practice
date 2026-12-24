from pathlib import Path

files = ['dogs.txt','cats.txt']
for file in files:
    path = Path(f'/storage/emulated/0/xash/{file}')
    try:
        print(path.read_text())
        print()
    except FileNotFoundError:
        print(f'The file "{file}" appears to be missing')
