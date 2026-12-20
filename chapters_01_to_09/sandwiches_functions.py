def sandwich_order(*item) :
    """
    accepts a list of items a person wants on sandwich
    and displays them
    """
    print("Your sandwich contains:")
    for ingredient in item :
        print(f">{ingredient.title()}")
    print()
                                    
