
class hola:
    def __init__(self,marca,modelo,precio):
        self.medelito=modelo
        self.precito=precio
        self.marquita=marca

    def despedido(self):
        print(f"jajsjsjs tu celar te costo {self.precito}")

    def __str__(self):
        return f"Marca: {self.marquita}, Modelo: {self.medelito}, Precio: {self.precito}"

celar1=hola("Samsung","A20S",100)
celar2=hola("Apple","Iphone",9999)


print(celar2.marquita)

celar1.despedido()
