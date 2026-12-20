def print_models(initial_model_list, final_model_list):
    """
    Tranfers models from a initial_model_list to 
    final_model_list display message"print models"
    """ 
    print("Currently:")
    while initial_model_list:
        model = initial_model_list.pop()
        print(f"-Printing {model.title()}")
        final_model_list.append(model)
    print()

def show_completed_models(final_model_list):
    """shows models from final_model_list"""
    print("Here are the completed models:")
    for model in final_model_list:
        print(f">{model}")
    print()
