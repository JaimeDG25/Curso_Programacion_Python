
class Persona():
    def __init__(self,nombre,edad):
        self.nombre=nombre
        self.edad=edad
    def hablar(self):
        print("Hablando por casualidad")

class Artista():
    def __init__(self,habilidad):
        self.habilidad=habilidad
    def magia(self):
        print(f"Esta es mi habilidad {self.habilidad}")

#La clase hereda 2 clases que serian Persona y Artista pero esta vez con la clase 
#Tambien esta clase tiene un metodo llamado presentarse el cual utiliza 2 tipos de returns
#El prime return usar self donde hace referencia al mismo metodo de la clase
#El segundo return usa super el cual referencia al metodo de lc alse donde se esta llamando
class Empleado_Artista(Persona,Artista):
    def __init__(self,nombre,edad,habilidad,salario):
        Persona.__init__(self,nombre,edad)
        Artista.__init__(self,habilidad)
        self.salario=salario
    def magia(self):
        print ("JJSJSJS NO TENGO NINGUN A HABLIDAD")
    def presentarse(self):
        #return f"{self.magia()}"
        return f"{super().magia()}"
    
mago1= Empleado_Artista("Gaston",23,"Malabares",3500)
mago1.presentarse()

print("************************************************************************")
herencia1 = issubclass(Empleado_Artista,Persona)
herencia2 = issubclass(Empleado_Artista,Artista)
herencia3 = issubclass(Persona,Artista)
print(herencia1)
print(herencia2)
print(herencia3)
print("************************************************************************")

instancia1 = isinstance(mago1,Empleado_Artista)
instancia2 = isinstance(mago1,Persona)
instancia3 = isinstance(mago1,Artista)
print(instancia1)
print(instancia2)
print(instancia3)