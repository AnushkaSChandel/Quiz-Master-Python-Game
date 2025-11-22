import os

def clear_screen():
    """Clears the terminal screen."""
    # This command works on Windows (cls) and Mac/Linux (clear)
    os.system('cls' if os.name == 'nt' else 'clear')

def validate_input(prompt, valid_options):
    """
    Keeps asking user for input until they type a valid option.
    """
    while True:
        user_input = input(prompt).upper()
        if user_input in valid_options:
            return user_input
        print(f"Invalid input. Please enter one of {valid_options}")