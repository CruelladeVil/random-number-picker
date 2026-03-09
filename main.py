import random

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

number = random.randint(start, end)

print(f"🎲 Random number between {start} and {end}: {number}")
