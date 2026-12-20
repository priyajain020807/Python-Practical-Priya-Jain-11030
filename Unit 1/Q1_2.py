# Name: Priya Jain
# Roll Number: 11030
# Unit: 1
# Question Number: 1.2
# Program: Text Forensics & Password Policy Auditor

import re

paragraph = input("Enter a paragraph: ")
password = input("Enter candidate password: ")

words = paragraph.split()
sentences = len(re.findall(r'[.!?]+', paragraph))

print("\n========== TEXT FORENSICS REPORT ==========")

print("Total Words:", len(words))
print("Total Sentences:", sentences)
print("Total Characters:", len(paragraph))

uppercase = sum(1 for ch in paragraph if ch.isupper())
lowercase = sum(1 for ch in paragraph if ch.islower())
digits = sum(1 for ch in paragraph if ch.isdigit())
spaces = sum(1 for ch in paragraph if ch.isspace())
special = sum(1 for ch in paragraph if not ch.isalnum() and not ch.isspace())

print("\nCharacter Breakdown")
print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

palindrome_words = [
    word for word in words
    if len(word.strip(".,!?")) > 1
    and word.strip(".,!?").lower()
    == word.strip(".,!?")[::-1].lower()
]

print("\nPalindrome Words:", palindrome_words)

reversed_words = [word[::-1] for word in words]

print("Reversed Words:", reversed_words)

masked_text = re.sub(
    r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',
    '[MASKED EMAIL]',
    paragraph
)

masked_text = re.sub(
    r'\b\d{10}\b',
    '[MASKED PHONE]',
    masked_text
)

print("\nMasked Preview:", masked_text)

print("\n========== PASSWORD SECURITY REPORT ==========")

rules = [
    len(password) >= 10,
    any(ch.isupper() for ch in password)
    and any(ch.islower() for ch in password),
    any(ch.isdigit() for ch in password),
    any(not ch.isalnum() and not ch.isspace()
        for ch in password),
    not any(ch.isspace() for ch in password)
]

rule_names = [
    "Minimum 10 characters",
    "Mixed uppercase and lowercase",
    "Contains a digit",
    "Contains a special symbol",
    "No spaces"
]

score = 0

for name, result in zip(rule_names, rules):
    print(name, ":", "Passed" if result else "Failed")

    if result:
        score += 1

print("\nPassword Strength:", score, "/ 5")

if score == 5:
    print("Strength: Very Strong")
elif score >= 3:
    print("Strength: Moderate")
else:
    print("Strength: Weak")