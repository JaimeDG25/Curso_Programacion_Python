
class Humano ():
    def __init__(self,nombre,edad,nacionalidad):
        self.name=nombre
        self.age=edad
        self.natio=nacionalidad
    def hablando(self):
        print("HABLANDO SOLO UN POQUITO")

class Peruano(Humano):
    pass
class Chileno(Humano):
    pass

class Empleado(Humano):
    def __init__(self,nombre,edad,nacionalidad,trabajo,pago):
        super().__init__(nombre,edad,nacionalidad)
        self.work=trabajo
        self.page=pago
    def hablando(self):
        print(f"La profesion: {self.work}; Con paga: {self.page}")

class Estudiante(Humano):
    def __init__(self,nombre,edad,nacionalidad,curso,ciclo):
        super().__init__(nombre,edad,nacionalidad)
        self.course=curso
        self.ciclo=ciclo
    def hablando(self):
        print(f"El estudiante del ciclo: {self.ciclo}; Con el curso: {self.course}")

persona1= Peruano("Glogloking",28,"Peruano")
persona2= Chileno("Glonutg",282,"CHILENO")
superpersona= Empleado("Ransio",43,"Egipcio","Programador",4500)
superestudiante= Estudiante("Nasa",18,"Japon","Hacking",5)

print(persona1.name)
print(persona1.age)
print(persona1.natio)
print(persona2.name)
print(persona2.age)
print(persona2.natio)

superpersona.hablando()
superestudiante.hablando()