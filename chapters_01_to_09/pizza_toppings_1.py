message = "What topping do you want for your pizza"
message += "\n Or just say enough if your fine : " 
topping = ""
while topping != 'enough':
    topping = input(message)
    topping = topping.lower()
    if topping != 'enough':
        print(f"Adding {topping}!")                                
