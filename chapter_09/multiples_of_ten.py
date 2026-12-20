flag = True 
while flag:
    number = input("\nIf you give me a number I will tell you if it's a multiple of ten.\n Just say no if you don't want to give it a try : ")  
    number = number.lower()
    if number == 'no':
        flag = False
    else:
        number = int(number)
        if number % 10 == 0 :
            print("It is a multiple of ten")
        else:
            print("It is not a multiple of ten")
