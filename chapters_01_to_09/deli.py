sandwich_orders = ['cheese','pastrami','chicken','beef','pastrami','tuna','pastrami','vegie',]
finished_sandwiches = []

while sandwich_orders:
    current_sandwich = sandwich_orders.pop()
    print(f"I made your {current_sandwich} sandwich")
    finished_sandwiches.append(current_sandwich)
print("\nI made the following sandwiches for you:")
for finished_sandwich in finished_sandwiches:
    print(f"{finished_sandwich.title()} sandwich")

