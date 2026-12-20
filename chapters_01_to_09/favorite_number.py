fav_no = {
    'valor' : [134,90],
    'peace' : [9],
    'ivory' : [77,100],
    'cole' : [999,12,47],
    'thorne' : [0,1],
    }
for name, number in fav_no.items():
    if len(number) == 1:
        print(f"\n{name.title()}'s favorite number is {number[0]}")
    else:
        print(f"\n{name.title()}'s favorite numbers are:")
        for numbers in number:
            print(numbers)