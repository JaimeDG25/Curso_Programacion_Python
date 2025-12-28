
#Creando una clase con atributos
class Celar():
    marca="Samgun"
    modelo="s23"
    precio=1500
#Creando un objeto a partir de la instancia de la clase 
cel=Celar()
cel1=Celar()
#Imprimiendo los atributos de la clase
print(cel.marca)
print(cel1.modelo)
print(cel1.precio)

#Modificando los atributos de la clase
cel.marca="Esto algun dia se te olvidara"
print(cel.marca)

print("-----------------------------------------------------------------------")
#Creando una clase con un metodo especial llamado init para usarlo como un constructor 
class Especial():
    def __init__(self,nombre,juego):
        self.user=nombre + "elmascapito"
        self.game=juego
    def datos(self):
        return f"Hola como estas {self.user} veo que estas jugando {self.game}"
    
funcion_especial=Especial("Miguelito","Lefsito")
funcion_especial_omega=Especial("Fernandito","tHE DORETS")
print(funcion_especial.datos())
print(funcion_especial.user)
print(funcion_especial.game)
print(funcion_especial_omega.datos())

print("........................................................")
#Creando varios metodos dentro de clases 
class Pokemon():
    def __init__(self,nombre,tipo,movimiento):
        self.name=nombre
        self.tip=tipo
        self.mov=movimiento
    def capturar(self):
        return (f"El pokemon {self.name} de tipo {self.tip} ha sdo capturado")
    def atacar(self):
        print (f"El pokemon esta atacando")
    def curar(self):
        print("El pokemon se esta curando ")
    def aprender(self):
        return(f"El pokemon esta aprendiendo un nuevo movimiento : {self.mov}")

pokemon1= Pokemon("Charmandder","Fuego","Garra metal")
pokemon2= Pokemon("Mewtwo","Psiquico","Supremo")

print(pokemon2.capturar()) #Cuando utilizas return debes usar la funcion print 
pokemon2.atacar() #Cuando usas print en el metodo ya no es necesario
pokemon2.curar()
print(pokemon2.aprender())

