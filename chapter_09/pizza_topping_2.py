message = "What topping do you want for your pizza"
message += "\n Or just say enough if your fine : "
while True:
    topping = input(message)
    topping = topping.lower()
    if topping == 'enough':
        break
    else:
        print(f"Adding {topping}!")
                                
