import random
from collections import Counter
n = int(input("Enter the Rolling Number : "))
rolls_list = []
for i in range(n):
    number = random.randint(1, 6)
    rolls_list.append(number)
counts = Counter(rolls_list)
print("Face  Count  Probability")
for face in range(1, 7):
    count = counts[face]
    prob= count / n
    print(face, "   ", count, "   ", prob)