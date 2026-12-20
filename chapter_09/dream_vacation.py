poll = {}
continuation = True
while continuation:
    name = input("What's your name? ")
    vacation = input(f"What is your dream vacation {name.title()}? ")
    poll[name] = vacation
    pass_questionaire = input("Would you like to pass this questionaire to someone else"
    "(yes/no) ")
    pass_questionaire = pass_questionaire.lower()
    if pass_questionaire == 'no':
        continuation = False
print()
print("---POLL RESULTS---")
for name, vacation in poll.items():
    print(f"{name.title()} would like to try {vacation.lower()}")
