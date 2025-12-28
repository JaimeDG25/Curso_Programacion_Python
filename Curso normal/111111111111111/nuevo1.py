
num = input("ingresa un limite de numeros: ")
num=int(num)

for a in range(num):
    if a%2!=0:
        continue
    print(a)
