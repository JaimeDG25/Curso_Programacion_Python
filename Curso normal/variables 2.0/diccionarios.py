#creando diccionarios con dict()
diccionario = dict(nombre="lucas",apellido="dalto")
print(diccionario)

#las listas no pueden ser claves y usamos frozenset para meter conjuntos
diccionario = {frozenset(["dalto","rancio" ]):"jajas"}
print(diccionario)

#creando diccionarios con fromkeys() valor por defecto: none
diccionario = dict.fromkeys(["nombre","apellido"])
print(diccionario)

#creando diccionarios con fromkeys() cambiando el valor por defecto a "no se"
diccionario = dict.fromkeys(["nombre","apellido"],"Hay no se")
print(diccionario)