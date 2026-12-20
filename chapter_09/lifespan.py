from random import randint

for number in range(1000):
    alive = True
    age = 17  # Born in 2009 (as of 2026)
    while alive:
        # 1 in 1,000 annual risk (0.1%)
        if randint(1, 1000) == 1:
            alive = False
        else:
            age += 1
    print(f"Simulated lifespan: {age} years old")
