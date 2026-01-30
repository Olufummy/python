import random

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "!@#$%^&*()-_=+[]{}|;:',.<>?/`~"
chars = letters + numbers + symbols

print("Welcome to the Password Generator!")
password = ""
for x in range(16):
    password += random.choice(chars)
    if (x + 1) % 4 == 0 and x < 15:
        password += "-"
        
print("Generated Password: " + password)
print("Keep it safe and secure!")
