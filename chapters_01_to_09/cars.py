def car_info(manufact, model,**make_car) :
    """stores information about a car in a dictionary."""
    make_car['manufacturer'] = manufact
    make_car['model_name'] = model
    return make_car
    
car = car_info('lamborghini', 'gallardo', car_colour = 'red',)
print(car)
