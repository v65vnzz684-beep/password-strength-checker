import string
def check_password(password):
    score = 0
    if len(password) >= 8:
        score += 1  
    if any(char.isupper() for char in password):
        score += 1
    if any(char.isdigit() for char in password):
        score += 1
    if any(char in string.punctuation for char in password):
        score += 1

    if score == 4:
        return "Strong"
    elif score >= 2:
        return "Medium"
    else:
        return "Weak"
    

print("\n" + "=" * 50)
print("      🔐 PASSWORD STRENGTH CHECKER")
print("=" * 50 + "\n")

password = input("Enter your password: ") 

strength = check_password(password)

print(f"Your password is {strength}")
    

