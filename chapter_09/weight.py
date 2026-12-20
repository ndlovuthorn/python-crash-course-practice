weight = int(input("Weight: "))
scale = input("(K)g or (L)bs: ").upper()
if scale == 'K':
    weight /= 0.45
    print("Weight in kg: "+str(weight))
elif scale == 'L':
    weight *= 0.45
    print("Weight in Lbs: "+str(weight))