import random

frases = [
    "frase 1",
    "frase 2",
    "frase 3",
]
for f in frases:
    print(f)

frase_objetivo = random.choice(frases)
print("Frase elegida aleatoriamente:", frase_objetivo)

frase_insertada= input(f"INGRESE LA FRASE QUE SE MUESTRA {frase_objetivo} :\n")