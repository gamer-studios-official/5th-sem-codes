import random
n=int(input("Enter the Flipping Number:"))
heads=0
tails=0
for _ in range(n):
    flip=random.choice(["Heads","Tails"])
    if flip== "Heads" :
        heads+=1
    else :
        tails+=1
print("Number of Time gets Heads",heads)
print("Probability is ",heads/n)
print("Number of Time gets Tails",tails)
print("Probability is ",tails/n)
