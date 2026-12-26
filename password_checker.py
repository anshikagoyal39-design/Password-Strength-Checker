
import getpass

print("\n======================================")
print("       PASSWORD STRENGTH CHECKER")
print("======================================")
print("Check your password security safely.\n")

password = getpass.getpass("Enter your password: ")

common_passwords = [
    "password123",
    "admin123",
    "qwerty123",
    "12345678",
    "iloveyou"
]

if password.lower() in common_passwords:
    print("\n[!] PASSWORD STRENGTH: VERY WEAK")
    print("Warning: This is a commonly used password.")
    exit()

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

if any(not char.isalnum() and not char.isspace()
       for char in password):
    score += 1
else:
    feedback.append("Add a special character.")

print("\n-------------- RESULTS --------------")

if score <= 2:
    print("Password Strength: WEAK")
elif score <= 4:
    print("Password Strength: MEDIUM")
else:
    print("Password Strength: STRONG")

print("Security Score:", score, "/ 5")

if feedback:
    print("\nSuggestions:")
    for suggestion in feedback:
        print("-", suggestion)
else:
    print("\nGreat! All five basic checks passed.")

print("\nNote: This is a basic educational checker.")
print("It does not guarantee password security.")
print("--------------------------------------")
