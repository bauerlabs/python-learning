import random

name = input("What's your name? ")

print(f"\nWelcome, {name}!")

luck = random.randint(1, 100)

if luck >= 90:
    print("🍀 Legendary luck today!")
elif luck >= 70:
    print("😎 You're having a great day!")
elif luck >= 40:
    print("🙂 Today looks pretty normal.")
else:
    print("😅 Better stay away from casinos today!")

print(f"Your lucky number is: {luck}")