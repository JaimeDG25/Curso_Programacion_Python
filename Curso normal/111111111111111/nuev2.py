class Persona:
    def __init__(self,nombre,edad,nacionalidad):
        self.name=nombre
        self.age=edad
        self.nation=nacionalidad

class Empleado(Persona):
    def __init__(self,nombre,edad,nacionalidad,profesion,salario):
        super().__init__(nombre,edad,nacionalidad)
        self.carrera=profesion
        self.money=salario

individuo1=Empleado("Roberto",124,"Judio","Youtuber",99999)
print(individuo1.money)


