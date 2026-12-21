from pathlib import Path
"""Imports Path class from path library"""

path = Path('/storage/emulated/0/learning_python.txt')
contents = path.read_text().replace('Python','C')
print(contents)
print()
lines = contents.splitlines()
for line in lines:
    print(line)
