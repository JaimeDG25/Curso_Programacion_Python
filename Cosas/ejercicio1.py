import random

n1 = random.randint(1,6)
n2 = random.randint(1,6)
n3 = random.randint(1,6)
print(n1)
print(n2)
print(n3)
if n1 == 6 and n2 == 6 and n3== 6:
    print("Muy Bien")
elif n1 == 6 and n2 == 6 or n1==6 and n3==6 or n2==6 and n3==6:
    print("Bien")
elif n1==6 or n2==6 or n3==6:
    print("regluar")
else: 
    print("mal")