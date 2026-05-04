import re

def check_length(pw):
    return len(pw) >= 8

def check_uppercase(pw):
    return bool(re.search(r'[A-Z]', pw))

def check_lowercase(pw):
    return bool(re.search(r'[a-z]', pw))

def check_number(pw):
    return bool(re.search(r'[0-9]', pw))

def check_symbol(pw):
    return bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', pw))

def check_password(password):
    score = 0
    feedback = []

    if check_length(password):
        score += 20
    else:
        feedback.append("Use at least 8 characters")

    if check_uppercase(password):
        score += 20
    else:
        feedback.append("Add an uppercase letter (A-Z)")

    if check_lowercase(password):
        score += 20
    else:
        feedback.append("Add a lowercase letter (a-z)")

    if check_number(password):
        score += 20
    else:
        feedback.append("Add a number (0-9)")

    if check_symbol(password):
        score += 20
    else:
        feedback.append("Add a symbol (!@#$...)")

    if len(password) >= 12:
        score = min(score + 10, 100)

    if score <= 20:   rating = "Very Weak"
    elif score <= 40: rating = "Weak"
    elif score <= 60: rating = "Moderate"
    elif score <= 80: rating = "Strong"
    else:             rating = "Very Strong"

    return score, rating, feedback

def main():
    print("=== Password Strength Checker ===\n")
    while True:
        password = input("Enter password (or 'quit'): ")
        if password.lower() == 'quit':
            break
        if not password:
            continue
        score, rating, feedback = check_password(password)
        print(f"\nScore:  {score}/100")
        print(f"Rating: {rating}")
        if feedback:
            print("\nSuggestions:")
            for tip in feedback:
                print(f"  - {tip}")
        print("-" * 35 + "\n")

if __name__ == "__main__":
    main()