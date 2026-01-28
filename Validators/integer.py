def integer_validator(user_input, positive_only=True):
    if not user_input.strip():
        return False, "Input cannot be empty"

    if not user_input.isdigit():
        return False, "Input must be a number"
    
    number = int(user_input)
    
    if positive_only and number <= 0:
        return False, "Number must be positive"
    
    return True, number
