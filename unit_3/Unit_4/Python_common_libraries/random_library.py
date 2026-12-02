import random

print("Random Number:", random.randint(1, 100))

lst = [10, 20, 30, 40, 50]

print("Random Element:", random.choice(lst))

random.shuffle(lst)
print("Shuffled List:", lst)