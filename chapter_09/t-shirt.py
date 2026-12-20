def make_shirt(size = 'Large', printed_message = 'I love Python'):
    #prints a sentence summarizing the size of the shirt and the message printed on it
    print(f"\nThe size of the t-shirt is: {size.upper()}")
    print(f'And the message printed on it is "{printed_message.upper()}"')
make_shirt()
make_shirt(size = 'small',printed_message = 'Goat')
