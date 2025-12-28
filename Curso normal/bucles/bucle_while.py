
#creando un contador que va a ir sumandose
contador = 0

# mientras que la condicion se cumpla, el bucle se va seguir ejecutando
# (vuelta, tras vuelta se verifica la condicion)
while contador < 16:
    contador+= 1
    print(contador)

#Haciendo una calculadora simple con bucle while
num1=input("Dame un numero fijo: ")
num1=int(num1)
contador=0
while contador<=12:
    resultado= num1*contador
    print(f"{num1} * {contador} = {resultado}")
    contador+=1