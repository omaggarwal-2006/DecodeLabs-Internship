def check_password_strength(password):
    
    score = 0

    # Length Check
    if len(password) >= 8:
        score += 1

    # Uppercase Check
    if any(char.isupper() for char in password):
        score += 1

    # Number Check
    if any(char.isdigit() for char in password):
        score += 1

    # Symbol Check
    if any(not char.isalnum() for char in password):
        score += 1

    # Strength Result
    if score <= 1:
        return "Weak Password"
    elif score <= 3:
        return "Medium Password"
    else:
        return "Strong Password"


password = input("Enter Password: ")

result = check_password_strength(password)

print("\nPassword Strength:", result)