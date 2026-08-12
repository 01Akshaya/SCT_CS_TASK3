import string


password = input("Enter your password: ")

score = 0
feedback = []

if len(password) >= 8:
    score += 1
else:
    feedback.append("Use at least 8 characters.")

if any(char.isupper() for char in password):
    score += 1
else:
    feedback.append("Add an uppercase letter.")

if any(char.islower() for char in password):
    score += 1
else:
    feedback.append("Add a lowercase letter.")

if any(char.isdigit() for char in password):
    score += 1
else:
    feedback.append("Add a number.")

if any(char in string.punctuation for char in password):
    score += 1
else:
    feedback.append("Add a special character.")


if score == 5:
    print("Password Strength: Strong")
elif score >= 3:
    print("Password Strength: Medium")
else:
    print("Password Strength: Weak")

if feedback:
    print("\nSuggestions:")
    for item in feedback:
        print("-", item)