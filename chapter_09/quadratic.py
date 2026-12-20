def solve_equation(a, b, c):
    """Takes coefficients a, b, c of a quadratic equation 
    (ax² + bx + c = 0), calculates the discriminant and x values 
    provided the coefficients are integers"""
    if a == 0:
        print("Math error")
    else:
        delta = -4*a*c+b**2
        if delta < 0:
            print("The roots are non-real")
        else:
            x1 = (-b + delta**0.5) / (2 * a)
            x2 = (-b - delta**0.5) / (2 * a)
            if delta == 0:
                print(f"The roots are real,rational and are both = {x1}")
            elif delta**0.5 % 1 == 0:
                print(f"The roots are real and rational\nAnd: x = {x1} or x = {x2}")
            elif delta**0.5 % 1 != 0:
                print(f"The roots are real and irrational\nAnd: x = {x1} or x = {x2}")


print(
    "Hello(⁰^⁰)\nI can determine the nature of roots and the roots themselves of a quadratic"
    "\n(provided a,b, and c are integers otherwise I'll produce fake results (-_-) )\n"
    )
while True:
    try_again = input("If you wish to continue press Y,if not press anything other than it: ")
    try_again = try_again.upper()
    if try_again == "Y" or try_again == "YES":
        value_a = int(float(input('Please enter the value "a" of the equation: ')))
        value_b = int(float(input('Please enter the value "b" of the equation: ')))
        value_c = int(float(input('Please enter the value "c" of the equation: ')))
        solve_equation(value_a, value_b, value_c)
    else:
        break
