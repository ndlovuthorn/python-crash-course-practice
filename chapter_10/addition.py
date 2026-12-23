print("This program can output the sum of any two numbers")
print("(Press q to quit the program)")
while True:
    first = input("First Number: ")
    if first.lower() == 'q':
        break
    second = input("Second Number: ")
    if second.lower() == 'q':
        break
    try:
        answer = float(first) + float(second)
    except ValueError:
        print('One or both of your inputs are not numbers,try again!')
    else:
        print(f"The sum of the two numbers = {answer}")
        quit = input("If you would like to continue press y: ") 
        if quit.lower() == 'y' or quit.lower() == 'yes':
            continue
        else:
            break
