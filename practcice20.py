import random
n = random.randint(1, 10)
g = int(input("Guess a number 1-10: "))
print("Correct!" if g == n else f"Wrong, it was {n}")
