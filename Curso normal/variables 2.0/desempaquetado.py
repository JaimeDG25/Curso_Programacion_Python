
#creando los datos
datos_en_tupla = ("Lucas","Dalto",1000000,"una lista no desigualada")
datos_en_lista = ["Lucas","Dalto",1000000,"una lista desigualada"]

#desempaquetado
nombre,apellido,suscriptores,frase0 = datos_en_lista
nombre,apellido,suscriptores,frase1 = datos_en_tupla

#mostrando resultado
print(frase1)