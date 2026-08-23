password = input("Enter your password: ")

has_upper = False
has_lower = False
has_digit = False
has_special = False

missing = []

for char in password:
    if char.isupper():
        has_upper = True
    elif char.islower():
        has_lower = True
    elif char.isdigit():
        has_digit = True
    else:
        has_special = True

if not has_upper:
    missing.append("uppercase letter")

if not has_digit:
        missing.append("number")

if not has_lower:
            missing.append("lowercase letter")
if not has_special:
                missing.append("special character")

if missing:
    print("Missing:")
    for item in missing:
        print("-", item)
if len(password) >= 8 and has_upper and has_lower and has_digit and has_special:
    print("Strong password")
else:
    print("Weak password")
