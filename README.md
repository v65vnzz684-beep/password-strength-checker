# Password Strength Checker

A Python implementation of a Password Strength Checker, built as part of the **DecodeLabs Cybersecurity Industrial Training Program (Batch 2026)** — Project 1.

---

## What Is a Password Strength Checker?

A Password Strength Checker evaluates a password based on common security requirements and assigns a strength rating. Strong passwords help protect user accounts from unauthorized access, brute-force attacks, and credential-guessing attempts.

This project analyzes a password using four criteria:

- Minimum length of 8 characters
- Presence of uppercase letters
- Presence of numbers
- Presence of special characters

Based on the number of requirements met, the password is classified as **Weak**, **Medium**, or **Strong**.

---

## Features

- Checks whether the password is at least 8 characters long
- Detects uppercase letters (`A-Z`)
- Detects numeric digits (`0-9`)
- Detects special characters (`!@#$%^&*`, etc.)
- Assigns a strength rating based on security requirements
- Simple and beginner-friendly implementation

---

## Example Session

```text
Enter your password: Password123!

Your password is Strong
```

```text
Enter your password: hello123

Your password is Medium
```

```text
Enter your password: abc

Your password is Weak
```

---

## How the Code Works

```python
if len(password) >= 8:
    score += 1

if any(char.isupper() for char in password):
    score += 1

if any(char.isdigit() for char in password):
    score += 1

if any(char in string.punctuation for char in password):
    score += 1
```

The program checks four password security requirements. Each satisfied condition adds one point to the overall score.

### Strength Rating Logic

| Score | Rating |
|---------|---------|
| 4 | Strong |
| 2–3 | Medium |
| 0–1 | Weak |

---

## Project Structure

```text
password-strength-checker/
│
├── password_checker.py   # main password strength checker script
└── README.md             # project documentation
```

---

## Limitations

This project performs basic password analysis and is intended for educational purposes. It does not:

- Check for common dictionary passwords
- Detect leaked or compromised passwords
- Analyze password entropy
- Validate against real-world security databases

---

## Concepts Covered

- Password Security Fundamentals
- Authentication Best Practices
- String Processing in Python
- Conditional Statements
- Functions
- Input Validation
- Cybersecurity Awareness

---

## Part of DecodeLabs Cybersecurity Training

> **Project 1 — Authentication & Password Security Fundamentals**  
> Batch 2026 | Powered by DecodeLabs  
> www.decodelabs.tech

---

## 📄 License

This project is open source and available under the MIT License.
