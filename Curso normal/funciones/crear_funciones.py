
#creando una funciòn simple
#def saludar():
#   print("Hola lucas, mi maestro ¿Como andas?")
    
#ejecutando la funcion simple
#saludar()

#crear una funcion que tenga parametros
def saludar(nombre,sexo):
    sexo = sexo.lower()
    if (sexo == "mujer"):
        adjetivo = "reina"
    elif (sexo == "hombre"):
        adjetivo = "titan"
    else:
        adjetivo = 'jamonada'
    print(f"Hola {nombre}, mi {adjetivo} ¿Como andas?")
    
name= input("ingresa tu nombre ser extraño: ")
genero= input("Dime que eres?: ")    
saludar(name,genero)


#crear una funcion que nos retorne multiples valores
def crear_contraseña_random(num):
    chars = "abcdefghij"
    num_entero = str(num)
    num = int(num_entero[0])
    c1 = num - 1
    c2 = num - 2
    c3 = num 
    c4 = num - 4
    c5 = num - 3
    contraseña = f"{chars[c1]}{chars[c2]}{chars[c3]}{chars[c4]}{chars[c5]}{num*2}"
    return contraseña,num
    
#desempaquetando la funciòn
entrar=input("Oe ingresame un numero: ")
password,primer_numero = crear_contraseña_random(entrar)

#mostrando los resultados obtenidos y los datos utilizados para obtenerlo
print(f"Tu contraseña nueva es: {password}")
print(f"El nùmero utilizado para crearla fue: {primer_numero}")




