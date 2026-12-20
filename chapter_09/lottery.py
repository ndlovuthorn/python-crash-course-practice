from random import choice
options = ('1','2','A','3','4','B','5','6','C','7','8','D','9','0','E')
loss = True
attempts = 1
while loss:
    winning_ticket = ""
    my_ticket =""
    for digit in range(4):
        chosen = choice(options)
        my_ticket += chosen
    for digit in range(4):
        winning = choice(options)
        winning_ticket += winning
    if my_ticket == winning_ticket:
        print(f"I won!\nAfter {attempts} attempts")
        loss = False
    else:
        attempts += 1
