message = "\nWant to know the price for a ticket,if yes"
message += "\nHow old are you?"
message += "\n(Or Just say no if your fine) : "
flag = True
while flag:
    age = input(message)
    age = age.lower()
    if age == 'no':
        flag = False
    else:
        age = int(age)
        if age < 3 :
            print(f"Really!well the ticket is free if you really are {age}")
        elif age >= 3 and age <= 12 :
            print("The ticket is $10!")
        elif age > 12 :
            print("The ticket is $15!")
