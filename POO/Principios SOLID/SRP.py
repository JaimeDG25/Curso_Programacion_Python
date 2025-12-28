
class Auto():
    def __init__(self,tanque):
        self.posicion=0
        self.tanque=tanque

    def mover(self, distancia):
        if self.tanque.obtener_combustible() >= distancia/2:
            self.posicion += distancia
            self.tanque.usar_combustible(distancia/2)
        else:
            print("No hay suficiente gasolina para el viaje")
        return self.tanque.obtener_combustible()

    def obtener_posicion(self):
        return self.posicion

class Tanque():
    def __init__(self):
        self.combustible=100

    def agregar_combustible(self,cantidad):
        self.combustible +=cantidad

    def obtener_combustible(self):
        return self.combustible
    
    def usar_combustible(self,cantidad):
        self.combustible -=cantidad
        
    
tanque_numero1 = Tanque()
auto = Auto(tanque_numero1)

print(f"La distancia es de : {auto.obtener_posicion()}")
print(f"Lo que aun queda del tanque es {auto.mover(20)}")
print(f"La distancia es de : {auto.obtener_posicion()}")
print(f"Lo que aun queda del tanque es {auto.mover(30)}")
print(f"La distancia es de : {auto.obtener_posicion()}")
print(f"Lo que aun queda del tanque es {auto.mover(60)}")
print(f"La distancia es de : {auto.obtener_posicion()}")
print(f"Lo que aun queda del tanque es {auto.mover(70)}")




