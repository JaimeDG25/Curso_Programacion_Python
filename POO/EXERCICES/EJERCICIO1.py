class Alumno():
    def __init__(self,nombre,grado,nota):
        self.nombre=nombre
        self.grado=grado
        self.nota=nota
    def mira (self):
        print(f"Datos del estudiantes {self.nombre} \n grado del alumnado: {self.grado} \n nota del alumnado : {self.nota}")
    def estudiar(self):
        print("Estudiando......")
    def jugar(self):
        print("Jugando ........")

name =input("INGRESA TU NOMBRE: ")
grade =input("INGRESA TU GRADO: ")
note =input("INGRESA TU NOTA: ")

estudiante = Alumno(name,grade,note)

estudiante.mira()

while (True):
    estudiar=input("Dame una acciozzzzn: ")
    if(estudiar.lower()=="estudiar"):
        estudiante.estudiar()
    elif (estudiar.lower()=="jugar"):
        estudiante.jugar()
    elif estudiar.lower() == "salir":  # Añade esta condición
        print("Saliendo del programa...")
        break
    else:
        print("Acción no reconocida, intenta de nuevo.")

