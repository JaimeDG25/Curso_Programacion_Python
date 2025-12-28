#creando un conjunto con set()
conjunto = set(["Dato 1"])

#metiendo un conjunto dentro de otro conjunto
conjunto1 = frozenset(["dato 1", "dato 2"])
conjunto2 = {conjunto1,"dato 3"}
print(conjunto2)

#Teoria de conjuntos

conjunto1 = {1,3,5,7}
conjunto2 = {2,4,6,8}

conjunto3 = {1,2,3,4}
conjunto4 = {2,4}

conjunto5 = frozenset([6,7,8,9,10])
conjunto6 = frozenset([1,2,3,4,5])
conconjunto= {conjunto5,conjunto6}
print(conconjunto)

#verificando si es un subconjunto
resultado = conjunto4.issubset(conjunto3)
resultado = conjunto4 <= conjunto3
print(resultado)

#verificando si es un superconjunto
resultado = conjunto3.issuperset(conjunto4)
resultado = conjunto3 > conjunto4
print(resultado)

#verificar si hay algùn nùmero en comun
resultado = conjunto2.isdisjoint(conjunto1)
print(resultado)
