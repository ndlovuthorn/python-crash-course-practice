message = "What topping do you want for your pizza"
message += "\n Or just say enough if your fine : " 
flag = True
while flag:
    topping = input(message)
    topping = topping.lower()
    if topping == 'enough':
        flag = False
    else:
        print(f"Adding {topping}!")
