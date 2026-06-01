import re
import hashlib
import random
import string

# Common weak passwords (uniqueness check idea)
common_passwords = [
    "123456", "password", "12345678", "qwerty",
    "admin", "welcome", "password123", "iloveyou"
]

def generate_strong_password():
    chars = string.ascii_letters + string.digits + "@$!%*?&"
    return ''.join(random.choice(chars) for _ in range(12))


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def check_password_strength(password):
    score = 0
    suggestions = []

    # Uniqueness check
    if password in common_passwords:
        return "Weak", ["This is a commonly used password"], generate_strong_password()

    # Length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Make password at least 8 characters")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters")

    # Numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add numbers")

    # Special characters
    if re.search(r"[@$!%*?&]", password):
        score += 1
    else:
        suggestions.append("Add special characters")

    # Strength level
    if score <= 2:
        strength = "Weak"
    elif score == 3 or score == 4:
        strength = "Medium"
    else:
        strength = "Strong"

    # Suggest strong password if weak or medium
    strong_suggestion = generate_strong_password()

    return strength, suggestions, strong_suggestion


# MAIN PROGRAM
password = input("Enter your password: ")

strength, suggestions, suggestion_password = check_password_strength(password)

print("\n--- PASSWORD REPORT ---")
print("Strength:", strength)

# Suggestions
if suggestions:
    print("\nImprovements:")
    for s in suggestions:
        print("-", s)

# Strong password suggestion
print("\nSuggested Strong Password:", suggestion_password)

# Cryptography concept (hashing)
hashed = hash_password(password)
print("\nSHA-256 Hashed Password (crypto concept):")
print(hashed)
